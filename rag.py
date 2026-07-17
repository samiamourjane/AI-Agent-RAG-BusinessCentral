from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

# =========================
# Load documents
# =========================

loader = PyPDFDirectoryLoader("Documents")
documents = loader.load()



# =========================
# Split documents
# =========================

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

chunks = text_splitter.split_documents(documents)


# =========================
# Create embeddings
# =========================

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.from_documents(chunks, embeddings)



llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

prompt = ChatPromptTemplate.from_template("""
You are an AI assistant specialized in Microsoft Dynamics 365 Business Central.

Answer the user's question ONLY using the information contained in the context below.

If the context does not contain enough information, answer:
"I could not find the answer in the provided documents."

Context:
{context}

Question:
{question}

Provide a clear, concise and well-structured answer.
""")

def retrieve_documents(question):
    return vectorstore.similarity_search(question, k=5)
