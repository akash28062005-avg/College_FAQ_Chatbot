from langchain_chroma import Chroma

CHROMA_PATH = "database/chroma_db"


def create_vector_store(chunks, embedding_model):

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory=CHROMA_PATH
    )

    return vectorstore


def load_vector_store(embedding_model):

    vectorstore = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embedding_model
    )

    return vectorstore