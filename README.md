# DocuMind – RAG-Based Document Assistant

**DocuMind** is an AI-powered document assistant that allows users to upload documents and ask questions based on their content. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate context-aware answers.

## Features

- Upload PDF, DOCX, and TXT documents.
- Extract and process document text.
- Split documents into smaller chunks.
- Generate semantic embeddings using Sentence Transformers.
- Store and retrieve embeddings using ChromaDB.
- Ask questions in natural language.
- Generate context-aware answers using Google Gemini.
- Display source document names and page-level citations.
- Manage uploaded documents with delete functionality.
- Interactive Streamlit interface.
- EasyOCR integration for scanned PDF processing (under testing).

## Tech Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM | Google Gemini |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Document Processing | PyPDF, python-docx |
| OCR | EasyOCR |
| Environment Management | python-dotenv |

## RAG Architecture

1. **Document Upload:** Users upload PDF, DOCX, or TXT files.
2. **Text Extraction:** Text is extracted from documents.
3. **Chunking:** Extracted text is divided into smaller overlapping chunks.
4. **Embedding Generation:** Sentence Transformers converts chunks into numerical vectors.
5. **Vector Storage:** ChromaDB stores embeddings and metadata.
6. **Similarity Search:** Relevant chunks are retrieved for user questions.
7. **Answer Generation:** Google Gemini generates answers using retrieved context.
8. **Source Attribution:** Relevant document names and page numbers are displayed.

## Project Structure

```text
DocuMind/
│
├── src/
│   ├── document_processor.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── rag_engine.py
│
├── tests/
├── assets/
│   └── screenshots/
├── uploads/
├── data/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/DocuMind-RAG-Document-Assistant.git
cd DocuMind-RAG-Document-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## Future Enhancements

- Improve handwritten document OCR accuracy.
- Support additional document formats.
- Add conversation export functionality.
- Improve retrieval accuracy and response evaluation.
- Deploy the application online.

## Author

**Sonam Chaudhary**  
B.Tech – Computer Science and Engineering

## License

This project is available for educational and learning purposes.
## Screenshots

### Dashboard
![Dashboard](assets/screenshots/dashboard.png)

### Document Upload
![Document Upload](assets/screenshots/upload.png)

### AI Chat
![AI Chat](assets/screenshots/chat.png)

### Source Citations
![Source Citations](assets/screenshots/sources.png)## Screenshots

### Dashboard
![Dashboard](assets/screenshots/dashboard.png)

### Document Upload
![Document Upload](assets/screenshots/upload.png)

### AI Chat
![AI Chat](assets/screenshots/chat.png)

### Source Citations
![Source Citations](assets/screenshots/sources.png)