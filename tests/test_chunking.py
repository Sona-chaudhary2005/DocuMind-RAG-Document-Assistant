
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.chunking import split_text

sample_text = """
DocuMind is an AI-powered document assistant.
It can read PDF, DOCX and TXT files.
It uses Retrieval Augmented Generation.
Documents are divided into smaller chunks.
These chunks help AI retrieve relevant information.
"""

chunks = split_text(sample_text, chunk_size=10, overlap=2)

print("Total chunks created:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}:")
    print(chunk)

print("\nChunking test completed successfully!")
