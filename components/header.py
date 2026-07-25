import streamlit as st


def render_header():

    documents_ready = (
        st.session_state.get("vector_store") is not None
    )

    status_text = (
        "AI Ready"
        if documents_ready
        else "Waiting for documents"
    )

    status_class = (
        "ready"
        if documents_ready
        else "waiting"
    )

    html = (
        '<div class="knowflow-header">'
        '<div class="knowflow-brand">'
        '<div class="knowflow-title">KnowFlow AI</div>'
        '<div class="knowflow-subtitle">'
        'AI-Powered Multi-Document Knowledge Assistant'
        '</div>'
        '</div>'
        f'<div class="knowflow-status-pill {status_class}">'
        '<span class="status-dot"></span>'
        f'{status_text}'
        '</div>'
        '</div>'
    )

    st.markdown(
        html,
        unsafe_allow_html=True,
    )