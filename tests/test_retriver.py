from app.ingestion import load_pdf
from app.chunking import split_documents
from app.vectorstore import create_vectorstore
from app.retriever import create_retriever


documents = load_pdf("data/documents/company.pdf")

chunks = split_documents(documents)

vectorstore = create_vectorstore(chunks)

retriever = create_retriever(vectorstore)

question = "What AI skills are required?"

results = retriever.invoke(question)

print("Number of retrieved chunks:", len(results))

for i, document in enumerate(results, start=1):

    print(f"\n--- Result {i} ---")
    print(document.page_content)
    print("Metadata:", document.metadata)