import hashlib

import streamlit as st

# ============================================================
# UI COMPONENTS
# ============================================================

from components.chat import render_chat
from components.footer import render_footer
from components.header import render_header
from components.sidebar import render_sidebar
from components.theme import load_theme


# ============================================================
# RAG UTILITIES
# ============================================================

from utils.loader import load_documents
from utils.splitter import split_documents
from utils.retriever import (
    create_vector_store,
    retrieve_documents,
    prepare_sources,
)
from utils.rag import generate_answer


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="KnowFlow AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# SESSION STATE
# ============================================================

def initialize_session_state():
    """
    Initialize all session-state variables used by KnowFlow AI.
    """

    defaults = {
        "vector_store": None,
        "documents": [],
        "chunks": [],
        "file_signature": None,
        "messages": [],
        "uploader_key": 0,
        "document_names": [],
        "stats": {
            "documents": 0,
            "pages": 0,
            "chunks": 0,
        },
    }

    for key, default_value in defaults.items():

        if key not in st.session_state:
            st.session_state[key] = default_value


# ============================================================
# FILE SIGNATURE
# ============================================================

def get_file_signature(uploaded_files):
    """
    Generate a SHA-256 fingerprint for the current uploaded
    document collection.

    This prevents documents from being reprocessed during
    normal Streamlit reruns.
    """

    hasher = hashlib.sha256()

    for uploaded_file in uploaded_files:

        hasher.update(
            uploaded_file.name.encode("utf-8")
        )

        hasher.update(
            str(uploaded_file.size).encode("utf-8")
        )

        hasher.update(
            uploaded_file.getvalue()
        )

    return hasher.hexdigest()


# ============================================================
# CLEAR CHAT
# ============================================================

def clear_chat_state():
    """
    Clear conversation history only.

    The uploaded documents and FAISS index remain available.
    """

    st.session_state.messages = []


# ============================================================
# CLEAR DOCUMENTS
# ============================================================

def clear_documents_state():
    """
    Completely reset the document workspace.

    Clears:
        - documents
        - chunks
        - vector store
        - file signature
        - document names
        - statistics
        - conversation

    The uploader key is incremented so Streamlit creates
    a fresh uploader widget.
    """

    st.session_state.vector_store = None

    st.session_state.documents = []

    st.session_state.chunks = []

    st.session_state.file_signature = None

    st.session_state.document_names = []

    st.session_state.stats = {
        "documents": 0,
        "pages": 0,
        "chunks": 0,
    }

    st.session_state.messages = []

    st.session_state.uploader_key += 1


# ============================================================
# DOCUMENT PROCESSING
# ============================================================

def process_documents(
    uploaded_files,
    current_signature,
):
    """
    Process uploaded PDFs and build the FAISS knowledge index.

    Pipeline:

        Uploaded PDFs
              ↓
        load_documents()
              ↓
        LangChain Documents
              ↓
        split_documents()
              ↓
        Text Chunks
              ↓
        Embeddings
              ↓
        FAISS Vector Store
    """

    try:

        # ----------------------------------------------------
        # LOAD DOCUMENTS
        # ----------------------------------------------------

        with st.spinner(
            "Reading your documents..."
        ):

            documents = load_documents(
                uploaded_files
            )

        if not documents:

            st.error(
                "No readable text was found in the uploaded PDFs."
            )

            return False


        # ----------------------------------------------------
        # SPLIT DOCUMENTS
        # ----------------------------------------------------

        with st.spinner(
            "Preparing document content..."
        ):

            chunks = split_documents(
                documents
            )

        if not chunks:

            st.error(
                "No searchable text chunks could be created."
            )

            return False


        # ----------------------------------------------------
        # CREATE VECTOR STORE
        # ----------------------------------------------------

        with st.spinner(
            "Creating knowledge index..."
        ):

            vector_store = create_vector_store(
                chunks
            )

        if vector_store is None:

            st.error(
                "The knowledge index could not be created."
            )

            return False


        # ----------------------------------------------------
        # SAVE TO SESSION STATE
        # ----------------------------------------------------

        st.session_state.documents = documents

        st.session_state.chunks = chunks

        st.session_state.vector_store = vector_store

        st.session_state.file_signature = (
            current_signature
        )

        st.session_state.document_names = [
            uploaded_file.name
            for uploaded_file in uploaded_files
        ]

        st.session_state.stats = {
            "documents": len(uploaded_files),

            # Our loader creates one LangChain Document
            # per loaded PDF page.
            "pages": len(documents),

            "chunks": len(chunks),
        }


        # A new knowledge base should start with
        # a fresh conversation.
        st.session_state.messages = []

        return True


    except Exception as error:

        st.error(
            f"Document processing failed: {error}"
        )

        return False


# ============================================================
# MAIN
# ============================================================

def main():

    # --------------------------------------------------------
    # INITIALIZE STATE
    # --------------------------------------------------------

    initialize_session_state()


    # --------------------------------------------------------
    # LOAD THEME
    # --------------------------------------------------------

    load_theme()


    # --------------------------------------------------------
    # HEADER
    # --------------------------------------------------------

    render_header()


    # --------------------------------------------------------
    # SIDEBAR
    # --------------------------------------------------------

    (
        uploaded_files,
        clear_chat,
        clear_documents,
    ) = render_sidebar(
        document_names=st.session_state.document_names,
        stats=st.session_state.stats,
    )


    # --------------------------------------------------------
    # CLEAR CHAT
    # --------------------------------------------------------

    if clear_chat:

        clear_chat_state()

        st.rerun()


    # --------------------------------------------------------
    # CLEAR DOCUMENTS
    # --------------------------------------------------------

    if clear_documents:

        clear_documents_state()

        st.rerun()


    # --------------------------------------------------------
    # PROCESS UPLOADED DOCUMENTS
    # --------------------------------------------------------

    if uploaded_files:

        current_signature = get_file_signature(
            uploaded_files
        )

        # Only rebuild the knowledge base when
        # the uploaded file collection changes.
        if (
            current_signature
            != st.session_state.file_signature
        ):

            processing_successful = process_documents(
                uploaded_files=uploaded_files,
                current_signature=current_signature,
            )

            if processing_successful:

                st.rerun()


    # --------------------------------------------------------
    # KNOWLEDGE BASE STATUS
    # --------------------------------------------------------

    documents_ready = (
        st.session_state.vector_store
        is not None
    )


    # --------------------------------------------------------
    # CHAT INTERFACE
    # --------------------------------------------------------

    question = render_chat(
        messages=st.session_state.messages,
        documents_ready=documents_ready,
    )


    # --------------------------------------------------------
    # HANDLE QUESTION
    # --------------------------------------------------------

    if question:

        # ----------------------------------------------------
        # SAVE USER MESSAGE
        # ----------------------------------------------------

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question,
            }
        )


        try:

            # ------------------------------------------------
            # RETRIEVE RELEVANT DOCUMENT CHUNKS
            # ------------------------------------------------

            with st.spinner(
                "Searching your documents..."
            ):

                relevant_docs = retrieve_documents(
                    st.session_state.vector_store,
                    question,
                )


            # ------------------------------------------------
            # GENERATE GROUNDED ANSWER
            # ------------------------------------------------

            with st.spinner(
                "Generating answer..."
            ):

                answer = generate_answer(
                    question,
                    relevant_docs,
                )


            # ------------------------------------------------
            # PREPARE SOURCES
            # ------------------------------------------------

            sources = prepare_sources(
                relevant_docs
            )


            # ------------------------------------------------
            # SAVE ASSISTANT MESSAGE
            # ------------------------------------------------

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                }
            )


        except Exception as error:

            # Store a clean message in conversation.
            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": (
                        "I couldn't generate an answer from "
                        "the uploaded documents right now."
                    ),
                    "sources": [],
                }
            )

            # Technical error remains outside the AI response.
            st.error(
                f"Answer generation failed: {error}"
            )


        # Chat history is rendered by render_chat().
        # Rerun instead of manually rendering the new messages.
        st.rerun()


    # --------------------------------------------------------
    # FOOTER
    # --------------------------------------------------------

    render_footer()


# ============================================================
# START APPLICATION
# ============================================================

if __name__ == "__main__":
    main()