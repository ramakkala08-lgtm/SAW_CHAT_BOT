
import os

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS


def create_database(embeddings):

    print("Loading documents...")

    with open("data.txt", "r", encoding="utf-8") as file:
        data = file.read()

    if not data.strip():
        raise ValueError("data.txt is empty!")

    print("Splitting documents...")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len
    )

    texts = text_splitter.create_documents([data])

    print("Creating FAISS database...")

    vectorstore = FAISS.from_documents(
        documents=texts,
        embedding=embeddings
    )

    db_path = os.getenv("VECTOR_DB_PATH", "vector_db")

    os.makedirs(db_path, exist_ok=True)

    vectorstore.save_local(db_path)

    print("Database created successfully!")

    return vectorstore
