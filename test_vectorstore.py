from rag.loader import load_all_documents
from rag.splitter import split_documents
from rag.embeddings import get_embedding_model
from rag.vectorstore import create_vector_store


# Load documents

documents = load_all_documents()


# Create chunks

chunks = split_documents(documents)


# Load embedding model

embedding_model = get_embedding_model()


# Create vector database

vectorstore = create_vector_store(
    chunks,
    embedding_model
)


print("\n========== VECTOR DATABASE RESULT ==========")

print("Documents Loaded :", len(documents))

print("Chunks Created :", len(chunks))

print("Vector Database Created Successfully ✅")