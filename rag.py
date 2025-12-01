import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

load_dotenv()

# -------------------------------------------------------
# 1. Load PDF
# -------------------------------------------------------
loader = PyPDFLoader("data/document.pdf")
docs = loader.load()

# -------------------------------------------------------
# 2. Chunking
# -------------------------------------------------------
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=120
)
chunks = splitter.split_documents(docs)

# -------------------------------------------------------
# 3. Embeddings (free, runs locally)
# -------------------------------------------------------
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-mpnet-base-v2")

# -------------------------------------------------------
# 4. ChromaDB Vector Store
# -------------------------------------------------------
db = Chroma.from_documents(
    chunks,
    embedding=embeddings,
    collection_name="docs"
)

retriever = db.as_retriever(search_kwargs={"k": 4})

# -------------------------------------------------------
# 5. LLM: Groq (Llama3-8B)
# -------------------------------------------------------
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

# -------------------------------------------------------
# 6. Prompt
# -------------------------------------------------------
prompt = ChatPromptTemplate.from_template("""
You are an assistant specialized in answering questions based on the provided documents.

Context:
{context}

Question: {question}

Answer:
""")

# -------------------------------------------------------
# 7. RAG Chain with LCEL (LangChain Expression Language)
# -------------------------------------------------------
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# -------------------------------------------------------
# 8. Question loop
# -------------------------------------------------------
print("📘 RAG Assistant with Groq ready!")
while True:
    q = input("\nAsk something about the PDF (or 'exit'): ")

    if q.lower() in ["exit", "quit"]:
        break

    answer = rag_chain.invoke(q)
    print("\n🟦 Answer:", answer)
