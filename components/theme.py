from pathlib import Path

import streamlit as st


BASE_DIR = Path(__file__).resolve().parent.parent
CSS_DIR = BASE_DIR / "assets" / "css"

VALID_THEMES = (
    "light",
    "dark",
)


def initialize_theme():
    """Initialize theme state."""

    if "theme" not in st.session_state:
        st.session_state.theme = "light"


def get_current_theme():
    """Return the currently selected theme."""

    initialize_theme()

    theme = st.session_state.theme

    if theme not in VALID_THEMES:
        theme = "light"
        st.session_state.theme = theme

    return theme


def load_theme():
    """Load the CSS stylesheet for the selected theme."""

    theme = get_current_theme()

    css_file = CSS_DIR / f"{theme}.css"

    if not css_file.exists():

        st.error(
            f"Theme stylesheet could not be found: "
            f"{css_file.name}"
        )

        return

    try:

        css = css_file.read_text(
            encoding="utf-8"
        )

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True,
        )

    except OSError as error:

        st.error(
            f"Failed to load the {theme} theme: "
            f"{error}"
        )


def theme_toggle():
    """
    Render the Light / Dark appearance selector.

    Changing theme does not modify documents,
    FAISS or conversation history.
    """

    initialize_theme()

    current_theme = get_current_theme()

    selected_theme = st.radio(
        "Appearance",
        options=[
            "Light",
            "Dark",
        ],
        index=(
            0
            if current_theme == "light"
            else 1
        ),
        horizontal=True,
        label_visibility="collapsed",
        key="theme_selector",
    )

    new_theme = selected_theme.lower()

    if new_theme != st.session_state.theme:

        st.session_state.theme = new_theme

        st.rerun()