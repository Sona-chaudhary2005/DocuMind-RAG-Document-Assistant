
from pathlib import Path
from pypdf import PdfReader
from docx import Document
from pdf2image import convert_from_path
import easyocr
import numpy as np


# Poppler installation path
POPPLER_PATH = (
    r"C:\Users\sona1\Downloads\Release-26.09.0-0 (1)"
    r"\poppler-26.09.0\Library\bin"
)

# EasyOCR reader (loaded only when required)
ocr_reader = None


def get_ocr_reader():
    global ocr_reader

    if ocr_reader is None:
        print("Loading EasyOCR model...")
        ocr_reader = easyocr.Reader(["en"], gpu=False)

    return ocr_reader


def extract_scanned_page(file_path, page_number):

    images = convert_from_path(
        str(file_path),
        first_page=page_number,
        last_page=page_number,
        dpi=200,
        poppler_path=POPPLER_PATH
    )

    reader = get_ocr_reader()

    image = np.array(images[0])

    extracted_text = reader.readtext(
        image,
        detail=0,
        paragraph=True
    )

    return "\n".join(extracted_text)


def extract_document_pages(file_path):

    file_path = Path(
        str(file_path).strip().strip('"').strip("'")
    )

    extension = file_path.suffix.lower()

    pages = []

    if extension == ".pdf":

        reader = PdfReader(str(file_path))

        for page_number, page in enumerate(reader.pages, start=1):

            # First try normal text extraction
            text = page.extract_text() or ""

            # If no readable text, use OCR
            if not text.strip():

                print(f"Scanned page detected: {page_number}")
                print("Running OCR...")

                text = extract_scanned_page(
                    file_path,
                    page_number
                )

            if text.strip():

                pages.append({
                    "page_number": page_number,
                    "text": text
                })

    elif extension == ".docx":

        doc = Document(str(file_path))

        text = "\n".join(
            paragraph.text
            for paragraph in doc.paragraphs
            if paragraph.text.strip()
        )

        if text.strip():

            pages.append({
                "page_number": None,
                "text": text
            })

    elif extension == ".txt":

        text = file_path.read_text(encoding="utf-8")

        if text.strip():

            pages.append({
                "page_number": None,
                "text": text
            })

    else:
        raise ValueError("Unsupported file format.")

    return pages


def extract_text(file_path):

    pages = extract_document_pages(file_path)

    text = ""

    for page in pages:

        if page["page_number"] is not None:
            text += f"\n[Page {page['page_number']}]\n"

        text += page["text"] + "\n"

    return text
