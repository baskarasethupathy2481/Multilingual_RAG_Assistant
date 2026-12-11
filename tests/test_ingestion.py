from app.ingestion import load_pdf

documents = load_pdf("data/documents/company.pdf")

print("Number of pages:", len(documents))

print("\nFirst page:")
print(documents[0].page_content)

print("\nMetadata:")
print(documents[0].metadata)