import os
from qdrant_client import QdrantClient
import cohere
from openai import OpenAI # Import OpenAI client
from dotenv import load_dotenv

load_dotenv()

# Clients
qdrant_client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY"),
)

cohere_client = cohere.Client(os.getenv("COHERE_API_KEY"))
# Initialize OpenAI client
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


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

    prompt = (
        f"Answer the question using the context below.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {query}\n\nAnswer:"
    )

    response = openai_client.chat.completions.create( # Use client.chat.completions.create
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You answer strictly from provided context."},
            {"role": "user", "content": prompt},
        ],
    )

    return response.choices[0].message.content # Access content correctly

