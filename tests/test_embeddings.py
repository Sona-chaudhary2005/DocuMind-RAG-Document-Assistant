
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.embeddings import generate_embeddings


sample_chunks = [
    "Artificial intelligence helps computers perform human-like tasks.",
    "Machine learning is a branch of artificial intelligence.",
    "Python is a popular programming language."
]

print("Generating embeddings...")

embeddings = generate_embeddings(sample_chunks)

print("\nEmbeddings generated successfully!")

print("Number of chunks:", len(embeddings))
print("Vector dimensions:", embeddings.shape)

print("\nFirst embedding:")
print(embeddings[0])

print("\nEmbedding test completed successfully!")
