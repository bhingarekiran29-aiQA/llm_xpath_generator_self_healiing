import os
from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage


def get_ollama_response(prompt: str) -> str:
    llm = ChatOllama(
        base_url=os.getenv("OLLAMA_API_URL", "http://localhost:11434"),
        model=os.getenv("OLLAMA_MODEL", "mistral"),
        temperature=float(os.getenv("OLLAMA_TEMPERATURE", 0)),
        num_predict=int(os.getenv("OLLAMA_MAX_TOKENS", 2048))
    )

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    return response.content
