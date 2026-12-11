
import os
import shutil
from tempfile import NamedTemporaryFile

from fastapi import FastAPI, File, Form, UploadFile
from app.ingestion import load_pdf
from app.chunking import split_documents
from app.vectorstore import create_vectorstore
from app.retriever import create_retriever
from app.rag import ask_question


app = FastAPI(
    title="Multilingual RAG AI Assistant",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Multilingual RAG AI Assistant is running"
    }


@app.post("/ask")
async def ask(
    file: UploadFile = File(...),
    question: str = Form(...)
):

    if not file.filename.lower().endswith(".pdf"):
        return {
            "error": "Only PDF files are supported."
        }

    with NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temp_file:

        shutil.copyfileobj(
            file.file,
            temp_file
        )

        temp_path = temp_file.name

    try:

        # 1. Load PDF
        documents = load_pdf(temp_path)

        # 2. Split into chunks
        chunks = split_documents(documents)

        # 3. Create vector database
        vectorstore = create_vectorstore(chunks)

        # 4. Create retriever
        retriever = create_retriever(vectorstore)

        # 5. Ask question
        answer, sources = ask_question(
            question,
            retriever
        )

        source_list = []

        for document in sources:

            source_list.append({
                "source": file.filename,
                "page": document.metadata.get(
                    "page", 0
                ) + 1
            })

        return {
            "question": question,
            "answer": answer,
            "sources": source_list
        }

    finally:

        os.remove(temp_path)