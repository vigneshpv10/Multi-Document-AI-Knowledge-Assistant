import streamlit as st


def _prepare_visible_sources(sources):
    """Clean and deduplicate sources."""

    if not sources:
        return []

    visible_sources = []
    seen = set()

    for source in sources:

        if not isinstance(source, dict):
            continue

        filename = (
            source.get("filename")
            or source.get("source")
            or source.get("doc_name")
        )

        if not filename:
            continue

        page = source.get("page")

        if page is None:
            page = source.get("page_number")

        key = (str(filename), page)

        if key in seen:
            continue

        seen.add(key)

        visible_sources.append(
            {
                "filename": str(filename),
                "page": page,
            }
        )

    return visible_sources


def _render_sources(sources):
    """Render assistant source citations."""

    visible_sources = _prepare_visible_sources(sources)

    if not visible_sources:
        return

    with st.expander(
        f"Sources ({len(visible_sources)})",
        expanded=False,
    ):

        for source in visible_sources:

            filename = source["filename"]
            page = source["page"]

            if page is not None:
                st.markdown(
                    f"**{filename}**  \nPage {page}"
                )
            else:
                st.markdown(
                    f"**{filename}**"
                )


def _render_empty_state(documents_ready):
    """Render the chat empty state."""

    if documents_ready:

        html = (
            '<div class="knowflow-empty-state">'
            '<div class="knowflow-empty-title">Ask your documents anything</div>'
            '<div class="knowflow-empty-body">'
            'Search, understand, summarize, and explore information across '
            'your uploaded documents using grounded AI retrieval.'
            '</div>'
            '</div>'
        )

    else:

        html = (
            '<div class="knowflow-empty-state">'
            '<div class="knowflow-empty-title">Upload documents to get started</div>'
            '<div class="knowflow-empty-body">'
            'Add one or more PDFs and KnowFlow AI will build a searchable '
            'knowledge base from them.'
            '</div>'
            '</div>'
        )

    st.markdown(
        html,
        unsafe_allow_html=True,
    )


def render_chat(messages, documents_ready):
    """Render conversation history and chat input."""

    if not messages:
        _render_empty_state(documents_ready)

    for message in messages:

        role = message.get("role", "assistant")

        if role not in ("user", "assistant"):
            role = "assistant"

        content = message.get("content", "")

        with st.chat_message(role):

            st.markdown(content)

            if role == "assistant":
                _render_sources(
                    message.get("sources", [])
                )

    if not documents_ready:
        return None

    question = st.chat_input(
        "Ask anything about your documents..."
    )

    if not question:
        return None

    question = question.strip()

    return question or None