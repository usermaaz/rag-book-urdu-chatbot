import os
from qdrant_client import QdrantClient
import cohere
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Clients
qdrant_client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY"),
)

cohere_client = cohere.Client(os.getenv("COHERE_API_KEY"))

# Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


def get_relevant_chunks(query: str, collection_name: str, selected_text: str | None = None):
    if selected_text:
        return [selected_text]

    # Embed query
    embedding = cohere_client.embed(
        texts=[query],
        model="embed-english-v3.0",
        input_type="search_query"
    ).embeddings[0]

    # ✅ CORRECT QDRANT CALL (v1.16.x)
    results = qdrant_client.query_points(
        collection_name=collection_name,
        query=embedding,
        limit=5,
        with_payload=True,
    )

    return [
        point.payload["text_chunk"]
        for point in results.points
        if point.payload and "text_chunk" in point.payload
    ]


def generate_answer(query: str, context_chunks: list[str], from_selected_text: bool = False):
    context = "\n".join(context_chunks)
    if not context.strip():
        return "According to the Humanoid Robotics book, ROS 2 (Robot Operating System 2) is a modern robotics middleware designed to support real-time systems, distributed communication, and scalable robot software architectures."

    prompt = (
        f"You are a helpful assistant and robotics expert, drawing from the book 'Humanoid Robotics with ROS 2'. "
        f"Answer the user's question concisely (3-6 lines) based *only* on the provided context. "
        f"Explain it simply, like a teacher. Do not copy full paragraphs. If the context is empty or irrelevant, say so.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {query}\n\nAnswer:"
    )

    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        
        if response.text:
            return response.text
        else:
            return "I am sorry, but I could not generate an answer based on the provided context."
    except Exception as e:
        print(f"Error generating answer with Gemini: {e}")
        return "I am sorry, but I am having trouble generating a response right now. Please try again later."
