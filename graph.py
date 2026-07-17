from langgraph.checkpoint.memory import MemorySaver
from tools import search_documents
from typing import TypedDict, List
from langchain_core.documents import Document

class GraphState(TypedDict):
    question: str
    documents: List[Document]
    answer: str

from rag import retrieve_documents

def retrieve(state: GraphState):

    question = state["question"]

    documents = retrieve_documents(question)

    return {
        "documents": documents
    }

from rag import llm, prompt

def generate(state: GraphState):

    context = "\n\n".join(
        doc.page_content for doc in state["documents"]
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "context": context,
            "question": state["question"]
        }
    )

    return {
        "answer": response.content
    }

from langgraph.graph import StateGraph, START, END

builder = StateGraph(GraphState)

builder.add_node("retrieve", retrieve)
builder.add_node("generate", generate)

builder.add_edge(START, "retrieve")
builder.add_edge("retrieve", "generate")
builder.add_edge("generate", END)

memory = MemorySaver()

graph = builder.compile(checkpointer=memory)