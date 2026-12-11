from app.ingestion import load_pdf
from app.chunking import split_documents


documents = load_pdf("data/documents/company.pdf")

chunks = split_documents(documents)

print("Number of pages:", len(documents))
print("Number of chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0].page_content)

print("\nMetadata:")
print(chunks[0].metadata)