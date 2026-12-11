'''from langchain_openai import OpenAIEmbeddings


def create_embedding_model():
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small"
    )

    return embeddings'''


from langchain_ollama import OllamaEmbeddings


def create_embedding_model():
    embeddings = OllamaEmbeddings(
        model="bge-m3",
        base_url="http://host.docker.internal:11434"
    )

    return embeddings
