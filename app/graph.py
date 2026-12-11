from typing import TypedDict

from langgraph.graph import StateGraph, START, END
#from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama


class RAGState(TypedDict):
    question: str
    context: str
    answer: str
    relevant: bool


llm = ChatOllama(
    model="llama3.1",
    temperature=0
)


def retrieve_documents(state, retriever):

    documents = retriever.invoke(
        state["question"]
    )

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    return {
        "context": context
    }


def grade_documents(state):

    prompt = f"""
    Determine whether the following context
    contains information relevant to the question.

    Question:
    {state["question"]}

    Context:
    {state["context"]}

    Answer only with:
    YES
    or
    NO
    """

    response = llm.invoke(prompt)

    result = response.content.strip().upper()

    return {
        "relevant": result == "YES"
    }


def generate_answer(state):

    prompt = f"""
    You are a professional multilingual AI assistant.

    Answer the question using ONLY the context.

    Do not invent information.

    Answer in the same language as the question.

    Context:
    {state["context"]}

    Question:
    {state["question"]}
    """

    response = llm.invoke(prompt)

    return {
        "answer": response.content
    }


def no_information(state):

    return {
        "answer": (
            "I could not find enough relevant "
            "information in the provided document."
        )
    }


def route_after_grading(state):

    if state["relevant"]:
        return "generate"

    return "no_information"

def build_rag_graph(retriever):

    graph = StateGraph(RAGState)

    graph.add_node(
        "retrieve",
        lambda state: retrieve_documents(
            state,
            retriever
        )
    )

    graph.add_node(
        "grade",
        grade_documents
    )

    graph.add_node(
        "generate",
        generate_answer
    )

    graph.add_node(
        "no_information",
        no_information
    )

    graph.add_edge(
        START,
        "retrieve"
    )

    graph.add_edge(
        "retrieve",
        "grade"
    )

    graph.add_conditional_edges(
        "grade",
        route_after_grading,
        {
            "generate": "generate",
            "no_information": "no_information"
        }
    )

    graph.add_edge(
        "generate",
        END
    )

    graph.add_edge(
        "no_information",
        END
    )

    return graph.compile()