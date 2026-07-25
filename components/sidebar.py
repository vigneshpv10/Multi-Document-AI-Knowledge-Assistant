import html

import streamlit as st

from components.theme import theme_toggle
from components.uploader import render_uploader


def render_sidebar(document_names, stats):
    """Render the KnowFlow AI sidebar."""

    with st.sidebar:

        brand_html = (
            '<div class="knowflow-sidebar-brand">'
            '<div class="knowflow-brand-title">KnowFlow AI</div>'
            '<div class="knowflow-brand-subtitle">Document intelligence workspace</div>'
            '</div>'
        )

        st.markdown(
            brand_html,
            unsafe_allow_html=True,
        )

        # Upload
        st.markdown(
            '<div class="knowflow-section-title">Upload PDFs</div>',
            unsafe_allow_html=True,
        )

        uploaded_files = render_uploader()

        if uploaded_files:
            st.caption(f"{len(uploaded_files)} PDF(s) selected")

        # Documents
        if document_names:

            st.markdown(
                '<div class="knowflow-section-title">Documents</div>',
                unsafe_allow_html=True,
            )

            for name in document_names:

                safe_name = html.escape(str(name))

                st.markdown(
                    f'<div class="knowflow-doc-pill">{safe_name}</div>',
                    unsafe_allow_html=True,
                )

        # Statistics
        stats = stats or {}

        st.markdown(
            '<div class="knowflow-section-title">Knowledge Stats</div>',
            unsafe_allow_html=True,
        )

        stats_html = (
            '<div class="knowflow-stats">'
            '<div class="knowflow-stat">'
            '<span class="knowflow-stat-label">Documents</span>'
            f'<span class="knowflow-stat-value">{stats.get("documents", 0)}</span>'
            '</div>'
            '<div class="knowflow-stat">'
            '<span class="knowflow-stat-label">Pages</span>'
            f'<span class="knowflow-stat-value">{stats.get("pages", 0)}</span>'
            '</div>'
            '<div class="knowflow-stat">'
            '<span class="knowflow-stat-label">Chunks</span>'
            f'<span class="knowflow-stat-value">{stats.get("chunks", 0)}</span>'
            '</div>'
            '</div>'
        )

        st.markdown(
            stats_html,
            unsafe_allow_html=True,
        )

        # Workspace
        st.markdown(
            '<div class="knowflow-section-title">Workspace</div>',
            unsafe_allow_html=True,
        )

        clear_chat = st.button(
            "Clear Chat",
            use_container_width=True,
            disabled=not bool(st.session_state.get("messages")),
        )

        clear_documents = st.button(
            "Clear Documents",
            use_container_width=True,
            disabled=(
                st.session_state.get("vector_store") is None
                and not bool(uploaded_files)
            ),
        )

        # Theme
        st.markdown(
            '<div class="knowflow-section-title">Theme</div>',
            unsafe_allow_html=True,
        )

        theme_toggle()

    return uploaded_files, clear_chat, clear_documents