
import chromadb
from pathlib import Path

# Create a persistent ChromaDB database
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "chroma_db"

client = chromadb.PersistentClient(
    path=str(DB_PATH)
)

# Create or connect to a collection
collection = client.get_or_create_collection(
    name="documind_documents",
    metadata={"hnsw:space": "cosine"}
)


def store_embeddings(chunks, embeddings, file_name):
    """
    Store text chunks and their embeddings in ChromaDB.
    Each chunk also stores its original page number.
    """

    if len(chunks) != len(embeddings):
        raise ValueError("Chunks and embeddings count must match.")

    if not chunks:
        return

    ids = [
        f"{file_name}_{i}"
        for i in range(len(chunks))
    ]

    metadatas = []

    for i, chunk in enumerate(chunks):

        if isinstance(chunk, dict):
            page_number = chunk.get("page_number")

            metadata = {
                "file_name": file_name,
                "chunk_index": i
            }

            if page_number is not None:
                metadata["page_number"] = page_number

        else:
            metadata = {
                "file_name": file_name,
                "chunk_index": i
            }

        metadatas.append(metadata)

    documents = [
        chunk["text"] if isinstance(chunk, dict) else chunk
        for chunk in chunks
    ]

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    print(f"Successfully stored {len(chunks)} chunks!")


def search_similar_chunks(query_embedding, top_k=3):
    """
    Search for the most relevant text chunks.
    """

    total_documents = collection.count()

    if total_documents == 0:
        return {
            "documents": [[]],
            "metadatas": [[]],
            "distances": [[]]
        }

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=min(top_k, total_documents)
    )

    return results


def delete_document(file_name):
    """
    Delete all embeddings belonging to a document.
    """

    collection.delete(
        where={"file_name": file_name}
    )

    print(f"Deleted embeddings for: {file_name}")
