from langchain_community.vectorstores import FAISS

from utils.embeddings import get_embeddings


def create_vector_store(chunks):
    """
    Create a FAISS vector store from document chunks.
    """

    if not chunks:
        raise ValueError("No document chunks were provided.")

    embeddings = get_embeddings()

    return FAISS.from_documents(
        documents=chunks,
        embedding=embeddings,
    )


def retrieve_documents(vector_store, query, k=4):
    """
    Retrieve the most semantically relevant chunks
    for the user's question.
    """

    if vector_store is None:
        return []

    if not query or not query.strip():
        return []

    return vector_store.similarity_search(
        query=query.strip(),
        k=k,
    )


def prepare_sources(documents):
    """
    Create a clean source list from retrieved chunks.

    Multiple chunks from the same document page are shown
    as one source.
    """

    sources = []
    seen = set()

    for doc in documents:

        filename = doc.metadata.get(
            "filename",
            doc.metadata.get(
                "source",
                "Unknown document",
            ),
        )

        page_index = doc.metadata.get("page")

        if page_index is not None:
            page = page_index + 1
        else:
            page = None

        # filename + page uniquely identifies the displayed source.
        key = (filename, page)

        if key in seen:
            continue

        seen.add(key)

        sources.append(
            {
                "filename": filename,
                "page": page,
            }
        )

    return sources