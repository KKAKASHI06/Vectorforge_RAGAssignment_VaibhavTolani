import os
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai
from retriever import keyword_search, semantic_search, hybrid_search

load_dotenv()

# FastAPI app
app = FastAPI(
    telemetry={
        "tracing": False,
        "metrics": False,
        "logs": False
    }
)


client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL_NAME = "gemini-3.5-flash-lite"

# Request structure
class AskRequest(BaseModel):
    query: str
    search_mode: str

@app.post("/ask")
def ask(request: AskRequest):

    query = request.query
    search_mode = request.search_mode

    # Select retrieval method
    if search_mode == "keyword":
        retrieved_chunks = keyword_search(query, k=3)

    elif search_mode == "semantic":
        retrieved_chunks = semantic_search(query, k=3)

    elif search_mode == "hybrid":
        retrieved_chunks = hybrid_search(query, k=3)

    elif search_mode == "none":
        retrieved_chunks = []

    else:
        return {"error": "Invalid search mode"}

    # Prepare context from retrieved chunks
    context = ""

    for chunk in retrieved_chunks:
        chunk_id = chunk.metadata.get("chunk_id", "unknown")

        context += f"\n[Chunk ID: {chunk_id}]\n"
        context += chunk.page_content + "\n"

    # Create prompt
    if search_mode == "none":
        prompt = f"""
        You are CampusHelp AI.
        Answer the student's question clearly.

        Question: {query}
        """

    else:
        prompt = f"""
        You are CampusHelp AI. Answer the student's question using ONLY
        the provided context. Cite the Chunk ID(s) used.

        If the answer is not in the context, reply:
        'I could not find this information in the campus handbook.'

        Context:
        {context}

        Question: {query}

        Answer:
        """

    response = client.models.generate_content(
    model=MODEL_NAME,
    contents=prompt
    )

    answer = response.text or ""

    # Hide sources when the answer is not found
    not_found_message = "I could not find this information in the campus handbook."

    if not_found_message.lower() in answer.lower():
        retrieved_chunks = []

    return {
        "answer": answer,
        "sources": [
            {
                "chunk_id": chunk.metadata.get("chunk_id", "unknown"),
                "text": chunk.page_content
            }
            for chunk in retrieved_chunks
        ]
    }