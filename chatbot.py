
from rag.embeddings import get_embedding_model
from rag.vectorstore import load_vector_store
from rag.retriever import create_retriever
from rag.llm import get_llm
from rag.prompt import get_prompt
from rag.rag_chain import create_rag_chain


print("Loading Existing Vector Database...")

embedding_model = get_embedding_model()

vectorstore = load_vector_store(
    embedding_model
)

retriever = create_retriever(
    vectorstore
)


# Load LLM

llm = get_llm()


# Load prompt

prompt = get_prompt()


# Create RAG Chain

rag_chain = create_rag_chain(
    retriever,
    prompt,
    llm

)


print("\n========== CGC FAQ CHATBOT ==========")
print("Type 'exit' to close chatbot\n")


while True:

    question = input("You: ")

    if question.lower() == "exit":
        print("Chatbot closed.")
        break


    response = rag_chain.invoke(question)


    print("\nBot:")
    print(response)

    print("\n----------------------------")