from app.ingestion import load_pdf
from app.chunking import split_documents
from app.vectorstore import create_vectorstore
from app.retriever import create_retriever
from app.rag import ask_question


documents = load_pdf(
    "data/documents/company.pdf"
)

chunks = split_documents(documents)

vectorstore = create_vectorstore(chunks)

retriever = create_retriever(vectorstore)

question  = "必要なAIスキルは何ですか?"

answer, sources = ask_question(
    question,
    retriever
)

print("\nANSWER:")
print(answer)

print("\nSOURCES:")

for document in sources:

    source = document.metadata.get("source")
    page = document.metadata.get("page")

    print(
        f"- {source} | Page {page + 1}"
    )