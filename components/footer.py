import streamlit as st


def render_footer():
    """Render the KnowFlow AI footer."""

    html = (
        '<div class="knowflow-footer">'
        '<span>KnowFlow AI</span>'
        '<span class="knowflow-footer-separator">•</span>'
        '<span>Grounded answers from your documents</span>'
        '</div>'
    )

    st.markdown(
        html,
        unsafe_allow_html=True,
    )