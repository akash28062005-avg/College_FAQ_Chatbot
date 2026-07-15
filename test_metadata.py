from rag.loader import load_all_documents
from rag.splitter import split_documents

documents = load_all_documents()
chunks = split_documents(documents)

print(chunks[0].metadata)
print()
print(chunks[-1].metadata)