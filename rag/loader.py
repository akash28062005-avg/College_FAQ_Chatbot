import os

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader,
)

import pandas as pd
from langchain_core.documents import Document

def load_pdfs(pdf_folder):
    documents = []

    for file in os.listdir(pdf_folder):
        if file.endswith(".pdf"):

            print(f"Loading PDF: {file}")

            pdf_path = os.path.join(pdf_folder, file)

            loader = PyPDFLoader(pdf_path)
            docs = loader.load()

            category = (
                file.replace(".pdf", "")
                    .replace("_", " ")
                    .title()
            )

            for doc in docs:
                doc.metadata.update({
                    "source": file,
                    "category": category
                })

            documents.extend(docs)

    return documents

def load_words(word_folder):
    documents = []

    for file in os.listdir(word_folder):
        if file.endswith(".docx"):

            print(f"Loading Word: {file}")

            word_path = os.path.join(word_folder, file)

            loader = Docx2txtLoader(word_path)
            docs = loader.load()

            category = (
                file.replace(".docx", "")
                    .replace(".word", "")
                    .replace("_", " ")
                    .title()
            )

            for doc in docs:
                doc.metadata.update({
                    "source": file,
                    "category": category
                })

            print(f"{file} -> {len(docs)} document loaded")

            documents.extend(docs)

    return documents


def load_excels(excel_folder):

    documents = []

    for file in os.listdir(excel_folder):

        if file.endswith(".xlsx"):

            print(f"Loading Excel: {file}")

            excel_path = os.path.join(excel_folder, file)

            df = pd.read_excel(excel_path)

            for index, row in df.iterrows():

                content = "\n".join(
                    [f"{column}: {row[column]}" for column in df.columns]
                )

                documents.append(
                    Document(
                        page_content=content,
                        metadata={
                            "source": file,
                            "category": os.path.splitext(file)[0].title(),
                            "row": index + 1
                        }
                    )
                )

            print(f"{file} -> {len(df)} rows loaded")

    return documents

def load_csvs(csv_folder):
    documents = []

    for file in os.listdir(csv_folder):

        if file.endswith(".csv"):

            print(f"Loading CSV: {file}")

            csv_path = os.path.join(csv_folder, file)

            df = pd.read_csv(csv_path)

            # Remove empty rows
            df = df.dropna(how="all")

            # Remove duplicate rows
            df = df.drop_duplicates()

            # Convert column names to lowercase
            df.columns = [col.strip().lower() for col in df.columns]

            # Check required columns
            required_columns = ["category", "question", "answer"]

            if all(col in df.columns for col in required_columns):

                for index, row in df.iterrows():

                    category = str(row["category"]).strip()
                    question = str(row["question"]).strip()
                    answer = str(row["answer"]).strip()

                    # Skip incomplete rows
                    if not question or not answer:
                        continue

                    content = f"""Category: {category}

Question:
{question}

Answer:
{answer}
"""

                    documents.append(
                        Document(
                            page_content=content,
                            metadata={
                                "source": file,
                                "category": category,
                                "row": index + 1,
                            },
                        )
                    )

            else:
                print(f"⚠ {file} does not contain category/question/answer columns.")

            print(f"{file} -> {len(documents)} FAQ documents loaded")

    return documents

def load_txts(txt_folder):

    documents = []

    for file in os.listdir(txt_folder):

        if file.endswith(".txt"):

            print(f"Loading TXT: {file}")

            txt_path = os.path.join(txt_folder, file)

            loader = TextLoader(txt_path, encoding="utf-8")
            docs = loader.load()

            category = (
                file.replace(".txt", "")
                    .replace("_", " ")
                    .title()
            )

            for doc in docs:
                doc.metadata.update({
                    "source": file,
                    "category": category
                })

            print(f"{file} -> {len(docs)} document loaded")

            documents.extend(docs)

    return documents


def load_all_documents():
    documents = []

    pdf_docs = load_pdfs("data/pdfs")
    word_docs = load_words("data/word")
    excel_docs = load_excels("data/excel")
    csv_docs = load_csvs("data/csv")
    txt_docs = load_txts("data/txt")

    documents.extend(pdf_docs)
    documents.extend(word_docs)
    documents.extend(excel_docs)
    documents.extend(csv_docs)
    documents.extend(txt_docs)

    print("\n========== DATA SUMMARY ==========")
    print(f"PDF Documents   : {len(pdf_docs)}")
    print(f"Word Documents  : {len(word_docs)}")
    print(f"Excel Documents : {len(excel_docs)}")
    print(f"CSV Documents   : {len(csv_docs)}")
    print(f"TXT Documents   : {len(txt_docs)}")
    print("--------------------------------")
    print(f"Total Documents : {len(documents)}")

    return documents