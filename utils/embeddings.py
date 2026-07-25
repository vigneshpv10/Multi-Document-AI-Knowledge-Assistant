import os

from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()


def get_embeddings():
    """
    Create and return the Gemini embedding model.
    """

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY was not found. Add it to your .env file."
        )

    return GoogleGenerativeAIEmbeddings(
        model="gemini-embedding-2",
        google_api_key=api_key,
    )