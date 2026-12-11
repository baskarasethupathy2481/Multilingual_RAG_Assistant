from evaluation.evaluate import (
    load_questions,
    keyword_score
)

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

questions = load_questions()

total_score = 0


for item in questions:

    question = item["question"]

    answer, sources = ask_question(
        question,
        retriever
    )

    score = keyword_score(
        answer,
        item["expected_keywords"]
    )

    total_score += score

    print("\nQuestion:")
    print(question)

    print("\nAnswer:")
    print(answer)

    print(f"\nScore: {score:.2%}")


average_score = (
    total_score / len(questions)
)

print(
    f"\nAverage Score: {average_score:.2%}"
)