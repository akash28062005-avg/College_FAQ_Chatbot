from rag.llm import get_llm


llm = get_llm()


response = llm.invoke(
    "Explain what a college hostel is."
)


print("\n========== LLM RESULT ==========")

print(response.content)