
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from src.document_processor import extract_document_pages
from src.chunking import split_pages
from src.embeddings import generate_embeddings

from src.vector_store import (
    store_embeddings,
    search_similar_chunks
)

# Load environment variables
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file.")

# Initialize Gemini client
client = genai.Client(api_key=api_key)


def ingest_document(file_path):
    """Read, split, embed and store a document with page metadata."""

    file_path = Path(file_path)

    # Extract page-wise content
    pages = extract_document_pages(file_path)

    if not pages:
        raise ValueError("No readable text found in document.")

    # Split pages into chunks
    chunks = split_pages(
        pages,
        chunk_size=500,
        overlap=50
    )

    if not chunks:
        raise ValueError("No text chunks could be created.")

    # Extract text for embedding generation
    chunk_texts = [
        chunk["text"]
        for chunk in chunks
    ]

    # Generate embeddings
    embeddings = generate_embeddings(chunk_texts)

    # Store chunks with page metadata
    store_embeddings(
        chunks,
        embeddings,
        file_path.name
    )

    return len(chunks)


def ask_question(question, top_k=3):
    """Retrieve relevant chunks and generate an answer with citations."""

    if not question.strip():
        raise ValueError("Please enter a question.")

    # Generate question embedding
    query_embedding = generate_embeddings([question])[0]

    # Retrieve relevant chunks
    results = search_similar_chunks(
        query_embedding,
        top_k=top_k
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]

    if not documents:
        return {
            "answer": "No documents found. Please upload a document first.",
            "sources": []
        }

    # Prepare context with source information
    context_parts = []
    sources = []

    for document, metadata in zip(documents, metadatas):

        file_name = metadata.get("file_name", "Unknown document")
        page_number = metadata.get("page_number")

        if page_number is not None:
            source_info = f"Source: {file_name}, Page: {page_number}"
        else:
            source_info = f"Source: {file_name}"

        context_parts.append(
            f"{source_info}\nContent: {document}"
        )

        source = {
            "file_name": file_name,
            "page_number": page_number
        }

        if source not in sources:
            sources.append(source)

    context = "\n\n".join(context_parts)

    # Create prompt
    prompt = f"""
    You are DocuMind, an AI document assistant.

    Answer the user's question using ONLY the information
    provided in the context.

    If the answer is not available in the context,
    clearly say that the uploaded documents do not
    contain enough information.

    Do not invent facts.

    Use the provided source information to identify
    which document pages support your answer.

    Context:
    {context}

    User Question:
    {question}

    Answer:
    """

    # Generate answer using Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return {
        "answer": response.text,
        "sources": sources
    }
