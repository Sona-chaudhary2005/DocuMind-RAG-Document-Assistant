
import json
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
MANIFEST_FILE = DATA_DIR / "documents.json"


def load_documents():
    DATA_DIR.mkdir(exist_ok=True)

    if not MANIFEST_FILE.exists():
        return []

    with open(MANIFEST_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_documents(documents):
    DATA_DIR.mkdir(exist_ok=True)

    with open(MANIFEST_FILE, "w", encoding="utf-8") as file:
        json.dump(documents, file, indent=4)


def add_document(file_name, file_path, chunks):
    documents = load_documents()

    # Prevent duplicate filenames
    if any(doc["file_name"] == file_name for doc in documents):
        return False

    documents.append({
        "file_name": file_name,
        "file_path": str(file_path),
        "chunks": chunks,
        "uploaded_at": datetime.now().strftime("%d-%m-%Y %H:%M")
    })

    save_documents(documents)
    return True
