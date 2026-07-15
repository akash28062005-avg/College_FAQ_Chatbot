from rag.loader import load_all_documents
from rag.splitter import split_documents


documents = load_all_documents()

chunks = split_documents(documents)


print("\n========== SPLITTER RESULT ==========")

print(f"Original Documents : {len(documents)}")

print(f"Total Chunks : {len(chunks)}")


print("\nFirst Chunk:")

print(chunks[0].page_content)