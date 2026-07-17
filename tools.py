from langchain_core.tools import tool
from rag import vectorstore

@tool
def search_documents(question: str) -> str:
    """
    Search Business Central documents.
    """

    results = vectorstore.similarity_search(question, k=5)

    return "\n\n".join(doc.page_content for doc in results)