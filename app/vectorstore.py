from langchain_chroma import Chroma
from app.embeddings import create_embedding_model


def create_vectorstore(chunks):

    embeddings = create_embedding_model()

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="chroma_db"
    )

    return vectorstore
