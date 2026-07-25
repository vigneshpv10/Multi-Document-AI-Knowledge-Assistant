import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()


def get_llm():
    """
    Create the Gemini model used to generate answers.
    """

    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError(
            "GOOGLE_API_KEY was not found in the .env file."
        )

    return ChatGoogleGenerativeAI(
        model="gemini-3.6-flash",
        google_api_key=api_key,
        temperature=0.2,
    )


def extract_text(content):
    """
    Extract only user-visible text from Gemini's response.

    Gemini/LangChain may return either a string or
    a list of structured content blocks.
    """

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts = []

        for block in content:

            if isinstance(block, dict):
                text = block.get("text")

                if text:
                    text_parts.append(text)

            elif isinstance(block, str):
                text_parts.append(block)

        return "\n\n".join(text_parts)

    return str(content)


def generate_answer(question, relevant_docs):
    """
    Generate an answer grounded only in retrieved documents.
    """

    if not relevant_docs:
        return (
            "I couldn't find relevant information "
            "in the uploaded documents."
        )

    context = "\n\n".join(
        doc.page_content
        for doc in relevant_docs
    )

    prompt = f"""
You are a document question-answering assistant.

Answer the user's question using ONLY the information contained
in the DOCUMENT CONTEXT below.

Rules:
- Do not use outside knowledge.
- Do not invent information.
- Give a clear and concise answer.
- Use lists when they improve readability.
- If the answer cannot be found in the provided context, respond exactly:
  "I couldn't find that information in the uploaded documents."

DOCUMENT CONTEXT:

{context}

USER QUESTION:

{question}

ANSWER:
"""

    llm = get_llm()

    response = llm.invoke(prompt)

    return extract_text(response.content)