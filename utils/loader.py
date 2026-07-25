import os
import tempfile

from langchain_community.document_loaders import PyPDFLoader


def load_documents(uploaded_files):
    """
    Load uploaded PDF files and return LangChain Document objects.

    Each page keeps the original uploaded filename in its metadata.
    """

    documents = []

    for uploaded_file in uploaded_files:
        temp_path = None

        try:
            # Save uploaded PDF temporarily because PyPDFLoader
            # expects a file path.
            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf",
            ) as temp_file:
                temp_file.write(uploaded_file.getbuffer())
                temp_path = temp_file.name

            # Load PDF pages.
            loader = PyPDFLoader(temp_path)
            docs = loader.load()

            # Replace temporary file path with original filename.
            for doc in docs:
                doc.metadata["source"] = uploaded_file.name
                doc.metadata["filename"] = uploaded_file.name

            documents.extend(docs)

        finally:
            # Remove temporary PDF even if loading fails.
            if temp_path and os.path.exists(temp_path):
                os.remove(temp_path)

    return documents