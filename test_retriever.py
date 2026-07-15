from rag.loader import load_all_documents
from rag.splitter import split_documents
from rag.embeddings import get_embedding_model
from rag.vectorstore import create_vector_store
from rag.retriever import create_retriever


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


# Create retriever

retriever = create_retriever(vectorstore)


# Test question

query = "What is hostel fee?"


results = retriever.invoke(query)


print("\n========== RETRIEVER RESULT ==========")

print("Question:")
print(query)


print("\nRelevant Information:\n")


for i, doc in enumerate(results, 1):
    print(f"\n----- Result {i} -----")
    print("Source:", doc.metadata.get("source"))
    print("Category:", doc.metadata.get("category", "N/A"))
    print(doc.page_content[:400])
    print()