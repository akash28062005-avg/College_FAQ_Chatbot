from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=50,
        separators=[
            "\n\n",
            "\n",
            ". ",
            "? ",
            "! ",
            " "
        ]
    )

    chunks = []

    for doc in documents:

        source = str(doc.metadata.get("source", "")).lower()

        # Don't split FAQ CSV
        if source.endswith(".csv"):
            chunks.append(doc)
            continue

        # Don't split Excel rows
        if source.endswith(".xlsx"):
            chunks.append(doc)
            continue

        # Don't split small documents
        if len(doc.page_content) < 700:
            chunks.append(doc)
            continue

        # Split only large documents
        split_docs = splitter.split_documents([doc])
        chunks.extend(split_docs)

    return chunks