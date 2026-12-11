'''from app.ingestion import load_pdf
from app.chunking import split_documents
from app.vectorstore import create_vectorstore


documents = load_pdf("data/documents/company.pdf")

chunks = split_documents(documents)

vectorstore = create_vectorstore(chunks)

print("Vector database created successfully!")
print("Number of chunks:", len(chunks))'''

from app.embeddings import create_embedding_model


def test_multilingual_embeddings():
    embeddings = create_embedding_model()

    texts = [
        "Artificial intelligence is transforming the world.",
        "செயற்கை நுண்ணறிவு உலகை மாற்றுகிறது.",
        "人工知能は世界を変えています。"
    ]

    vectors = embeddings.embed_documents(texts)

    print("Number of texts:", len(texts))
    print("Embedding dimensions:", len(vectors[0]))

    assert len(vectors) == 3
    assert all(len(vector) > 0 for vector in vectors)

    print("SUCCESS: Multilingual embeddings generated!")


if __name__ == "__main__":
    test_multilingual_embeddings()