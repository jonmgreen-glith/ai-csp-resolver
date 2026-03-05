from backend.llm.openai_provider import OpenAIProvider
from backend.llm.ollama_provider import OllamaProvider


def get_llm(provider):

    if provider == "ollama":
        return OllamaProvider()

    return OpenAIProvider()