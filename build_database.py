from rag.loader import load_all_documents
from rag.splitter import split_documents
from rag.embeddings import get_embedding_model
from rag.vectorstore import create_vector_store


def main():

    print("\n========== BUILDING VECTOR DATABASE ==========\n")

    # Load documents
    documents = load_all_documents()

    # Split documents
    chunks = split_documents(documents)

    # Load embedding model
    embedding_model = get_embedding_model()

    # Create ChromaDB
    create_vector_store(
        chunks,
        embedding_model
    )

    print("\n==============================================")
    print("Vector Database Built Successfully ✅")
    print("Database Location : database/chroma_db")
    print("==============================================\n")


if __name__ == "__main__":
    main()