
import os

from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from ingestion import create_database


# Load environment variables
load_dotenv()


# 1. Initialise embedding model

print("Loading embedding model...")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 2. Load existing database or create a new one

db_path = os.getenv("VECTOR_DB_PATH", "vector_db")

if (
    os.path.exists(os.path.join(db_path, "index.faiss"))
    and os.path.exists(os.path.join(db_path, "index.pkl"))
):

    print("Existing database found. Loading...")

    vectorstore = FAISS.load_local(
        db_path,
        embeddings,
        allow_dangerous_deserialization=True
    )

else:

    print("Database not found. Starting ingestion...")

    vectorstore = create_database(embeddings)


# 3. Initialise LLM

model = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.0,
    max_retries=2
)


print("RAG chatbot ready!")


# 4. Retrieve relevant context

def retrieve_context(query):

    results = vectorstore.similarity_search(
        query,
        k=3
    )

    context = "\n\n".join(
        result.page_content for result in results
    )

    return context


# 5. Generate answer

def generate_answer(question):

    question = question.strip()

    if not question:
        raise ValueError("Question cannot be empty")

    relevant_context = retrieve_context(question)

    prompt = f"""
You are an expert welding engineering tutor.

Answer the student's question accurately.

Rules:
1. Prioritise the supplied context.
2. Do not invent facts or historical information.
3. If the context is insufficient, clearly distinguish
   general engineering knowledge from retrieved information.
4. Explain scientific principles behind the process.
5. Use technically correct terminology.
6. Do not add irrelevant information.

Context:
{relevant_context}

Question:
{question}

Answer:
"""


    response = model.invoke(prompt)

    return response.content
