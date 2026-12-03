
import sys
from pathlib import Path

# Add the main project folder to Python path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.document_processor import extract_text

print("Welcome to DocuMind Document Reader!")
print("-" * 50)

file_path = input("Enter the full path of your document: ")

try:
    extracted_text = extract_text(file_path)

    if extracted_text.strip():
        print("\nDocument text extracted successfully!")
        print("-" * 50)
        print("Extracted Text:")
        print(extracted_text[:2000])
        print("-" * 50)
        print("Document reading test passed!")
    else:
        print("\nNo text found in this document.")

except FileNotFoundError:
    print("\nError: File not found. Please check the file path.")

except ValueError as error:
    print("\nError:", error)

except Exception as error:
    print("\nSomething went wrong:", error)
