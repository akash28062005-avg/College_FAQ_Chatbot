from rag.loader import load_all_documents
from rag.splitter import split_documents
from rag.embeddings import get_embedding_model


documents = load_all_documents()


chunks = split_documents(documents)


embedding_model = get_embedding_model()


vector = embedding_model.embed_query(
    "What is hostel fee?"
)


print("\n========== EMBEDDING RESULT ==========")

print("Vector Size:", len(vector))

print("First 10 Values:")

print(vector[:10])