
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.rag_engine import ingest_document, ask_question

print("Welcome to DocuMind RAG Assistant!")
print("-" * 50)

file_path = input("Enter document path: ")

try:
    print("\nProcessing document...")

    total_chunks = ingest_document(file_path)

    print("\nDocument processed successfully!")
    print(f"Total chunks stored: {total_chunks}")

    question = input("\nAsk a question about your document: ")

    print("\nGenerating answer...")

    result = ask_question(question)

    print("\nDocuMind Answer:")
    print("-" * 50)
    print(result["answer"])

    print("\nSources:")
    for source in result["sources"]:
        print("-", source)

    print("\nRAG test completed successfully!")

except Exception as error:
    print("\nError:", error)
