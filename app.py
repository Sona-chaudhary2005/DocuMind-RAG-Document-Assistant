
import streamlit as st
from pathlib import Path
import json

from src.rag_engine import ingest_document, ask_question
from src.vector_store import delete_document

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="DocuMind AI",
    page_icon="📚",
    layout="wide"
)

PROJECT_ROOT = Path(__file__).resolve().parent
UPLOAD_DIR = PROJECT_ROOT / "uploads"
DATA_DIR = PROJECT_ROOT / "data"
DOCUMENTS_FILE = DATA_DIR / "documents.json"

UPLOAD_DIR.mkdir(exist_ok=True)
DATA_DIR.mkdir(exist_ok=True)

# ---------------- DOCUMENT MANAGEMENT ----------------

def load_documents():
    """Load processed document names from JSON file."""
    if not DOCUMENTS_FILE.exists():
        return []

    try:
        with open(DOCUMENTS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []


def save_documents(documents):
    """Save processed document names to JSON file."""
    with open(DOCUMENTS_FILE, "w", encoding="utf-8") as file:
        json.dump(documents, file, indent=4)


def remove_document(file_name):
    """Delete document from ChromaDB and uploads folder."""

    if Path(file_name).name != file_name:
        raise ValueError("Invalid document filename.")

    delete_document(file_name)

    file_path = UPLOAD_DIR / file_name

    if file_path.exists():
        file_path.unlink()

    documents = load_documents()

    if file_name in documents:
        documents.remove(file_name)

    save_documents(documents)


# ---------------- SOURCE DISPLAY ----------------

def display_sources(sources):
    """Display source filenames and page-level citations."""

    if sources:
        with st.expander("📚 View Sources"):

            for source in sources:

                file_name = source["file_name"]
                page_number = source.get("page_number")

                if page_number is not None:
                    st.write(
                        f"📄 **{file_name}** — Page {page_number}"
                    )
                else:
                    st.write(f"📄 **{file_name}**")


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

processed_docs = load_documents()


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background-color: #10131c;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.hero {
    padding: 25px;
    border-radius: 16px;
    background: linear-gradient(120deg, #172554, #312e81);
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 38px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

div.stButton > button {
    border-radius: 10px;
    min-height: 42px;
}

div[data-testid="stMetric"] {
    background: #1c2230;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>📚 DocuMind AI</h1>
    <p>Your intelligent AI-powered document assistant.
    Upload documents, ask questions and discover insights.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("📂 Document Center")
    st.caption("Upload your files to get started.")

    uploaded_files = st.file_uploader(
        "Upload your documents",
        type=["pdf", "docx", "txt"],
        accept_multiple_files=True
    )

    if st.button("⚡ Process Documents", use_container_width=True):

        if uploaded_files:

            for uploaded_file in uploaded_files:

                try:
                    file_path = UPLOAD_DIR / uploaded_file.name

                    file_path.write_bytes(uploaded_file.getvalue())

                    with st.spinner(
                        f"Processing {uploaded_file.name}..."
                    ):
                        chunks = ingest_document(file_path)

                    if uploaded_file.name not in processed_docs:
                        processed_docs.append(uploaded_file.name)

                    save_documents(processed_docs)

                    st.success(
                        f"{uploaded_file.name}: {chunks} chunks processed!"
                    )

                except Exception as error:
                    st.error(
                        f"Error processing {uploaded_file.name}: {error}"
                    )

            st.rerun()

        else:
            st.warning("Please upload a document first.")

    st.divider()

    # ---------------- DOCUMENT LIST ----------------

    st.subheader("📑 Processed Documents")

    if processed_docs:

        for document in processed_docs:

            col1, col2 = st.columns([4, 1])

            with col1:
                st.write(f"📄 {document}")

            with col2:
                if st.button(
                    "🗑️",
                    key=f"delete_{document}",
                    help=f"Delete {document}"
                ):

                    try:
                        remove_document(document)
                        st.success(f"{document} deleted successfully!")
                        st.rerun()

                    except Exception as error:
                        st.error(f"Delete failed: {error}")

    else:
        st.info("No documents processed yet.")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# ---------------- DASHBOARD ----------------

col1, col2, col3 = st.columns(3)

col1.metric(
    "Documents Processed",
    len(processed_docs)
)

col2.metric(
    "Chat Messages",
    len(st.session_state.messages)
)

col3.metric(
    "Supported Formats",
    "3"
)

st.divider()


# ---------------- CHAT SECTION ----------------

st.subheader("💬 Chat with your Documents")

st.caption(
    "Ask questions and get answers based on your uploaded documents."
)

# Suggested questions

st.write("**Try asking:**")

suggestions = [
    "Summarize my document",
    "What are the main topics?",
    "Explain the important points"
]

suggestion_cols = st.columns(3)

for i, suggestion in enumerate(suggestions):

    if suggestion_cols[i].button(
        suggestion,
        use_container_width=True
    ):
        st.session_state.pending_question = suggestion
        st.rerun()


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):
            display_sources(message["sources"])


# ---------------- QUESTION INPUT ----------------

question = st.chat_input(
    "Ask anything about your documents..."
)

if "pending_question" in st.session_state:
    question = st.session_state.pop("pending_question")


# ---------------- GENERATE ANSWER ----------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("🤖 DocuMind is thinking..."):

            try:

                result = ask_question(question)

                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                # Display page-level citations
                display_sources(sources)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as error:
                st.error(f"Something went wrong: {error}")
