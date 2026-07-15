from rag.loader import load_all_documents
from rag.splitter import split_documents
from rag.embeddings import get_embedding_model
from rag.vectorstore import create_vector_store
from rag.retriever import create_retriever
from rag.llm import get_llm
from rag.prompt import get_prompt
from rag.rag_chain import create_rag_chain



# Load documents

documents = load_all_documents()


# Split documents

chunks = split_documents(documents)


# Embedding model

embedding_model = get_embedding_model()


# Create vector database

vectorstore = create_vector_store(
    chunks,
    embedding_model
)


# Retriever

retriever = create_retriever(
    vectorstore
)


# LLM

llm = get_llm()


# Prompt

prompt = get_prompt()


# Create RAG chain

rag_chain = create_rag_chain(
    retriever,
    llm,
    prompt
)



question = "What is hostel fee?"


response = rag_chain.invoke(question)


print("\n========== FINAL CHATBOT ANSWER ==========")

print(response)
results = retriever.invoke("What is hostel fee?")

for doc in results:
    print(doc.page_content)
    print("----------------")