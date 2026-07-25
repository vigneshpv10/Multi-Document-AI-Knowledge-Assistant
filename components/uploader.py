import streamlit as st


def render_uploader():
    """
    Render the multi-PDF uploader.

    uploader_key is incremented when Clear Documents is used,
    forcing Streamlit to create a fresh uploader widget.
    """

    uploader_version = st.session_state.get("uploader_key", 0)

    return st.file_uploader(
        "Upload Documents",
        type=["pdf"],
        accept_multiple_files=True,
        key=f"pdf_uploader_{uploader_version}",
        help="Upload one or more PDF documents to build your knowledge base.",
    )