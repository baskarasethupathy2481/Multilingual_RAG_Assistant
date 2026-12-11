
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


def create_llm():
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0
    )

    return llm


def create_rag_prompt():

    prompt = ChatPromptTemplate.from_template(
        """
        You are a helpful multilingual AI assistant.

        Answer the user's question using ONLY the provided context.

        Instructions:
        - Support Tamil, English, and Japanese.
        - Answer in the same language as the user's question.
        - Use only the information provided in the context.
        - Do not invent facts or information.
        - If the answer cannot be found in the context,
          say: "I don't know based on the provided documents."
        - If the context contains relevant information in another
          language, use that information to answer the question.

        Context:
        {context}

        Question:
        {question}

        Answer:
        """
    )

    return prompt

def ask_question(question, retriever):

    llm = create_llm()
    prompt = create_rag_prompt()

    documents = retriever.invoke(question)

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    messages = prompt.invoke({
        "context": context,
        "question": question
    })

    response = llm.invoke(messages)

    return response.content, documents
