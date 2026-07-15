from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda, RunnablePassthrough


def create_rag_chain(retriever, prompt, llm):

    def retrieve_context(question):

        docs = retriever.invoke(question)

        # Remove duplicate chunks
        unique_docs = []
        seen = set()

        for doc in docs:

            text = doc.page_content.strip()

            if text not in seen:
                seen.add(text)
                unique_docs.append(doc)

        # Combine all unique chunks
        context = "\n\n".join(
            doc.page_content
            for doc in unique_docs
        )

        return context

    rag_chain = (
        {
            "context": RunnableLambda(retrieve_context),
            "question": RunnablePassthrough(),
        }
        | prompt
        | llm
        | StrOutputParser()
    )

    return rag_chain