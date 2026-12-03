
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.embeddings import generate_embeddings
from src.vector_store import store_embeddings, search_similar_chunks


chunks = [
    "Artificial intelligence helps computers perform human-like tasks.",
    "Machine learning is a branch of artificial intelligence.",
    "Python is a popular programming language."
]

# Generate embeddings
embeddings = generate_embeddings(chunks)

# Store chunks in ChromaDB
store_embeddings(
    chunks,
    embeddings,
    "sample_document"
)

# Search for relevant information
query = "What is machine learning?"

query_embedding = generate_embeddings([query])[0]

results = search_similar_chunks(query_embedding, top_k=2)

print("\nSearch Results:")
print("-" * 50)

for document in results["documents"][0]:
    print(document)

print("\nVector database test completed successfully!")
