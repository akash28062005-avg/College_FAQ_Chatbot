from rag.loader import load_all_documents

documents = load_all_documents()

print("\n========== FINAL RESULT ==========")
print(f"Total Documents Loaded : {len(documents)}")