import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def get_llm(max_tokens: int = 2048):
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing")

    if not model:
        raise ValueError("GROQ_MODEL is missing")

    return ChatGroq(
        model=model,
        api_key=api_key,
        temperature=0.2,
        max_retries=2,
        timeout=60,
        max_tokens=max_tokens,
    )


def get_response(llm, prompt: str) -> str:
    response = llm.invoke(prompt)
    content = response.content

    if isinstance(content, str):
        return content

    return str(content)
