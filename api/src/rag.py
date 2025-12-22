import os
from qdrant_client import QdrantClient
from qdrant_client.models import Prefetch # Import Prefetch
import cohere
import openai
from dotenv import load_dotenv

load_dotenv()

qdrant_client = QdrantClient(
    url=os.getenv("QDRANT_URL"), 
    api_key=os.getenv("QDRANT_API_KEY"),
)

cohere_client = cohere.Client(os.getenv("COHERE_API_KEY"))
openai.api_key = os.getenv("OPENAI_API_KEY")

def get_relevant_chunks(query: str, collection_name: str, selected_text: str = None):
    """
    Get relevant text chunks from Qdrant based on a query, or use selected_text if provided.
    """
    if selected_text:
        return [selected_text]

    embedded_query = cohere_client.embed(
        texts=[query],
        model='embed-english-v3.0',
        input_type='search_query'
    ).embeddings[0]

    search_result = qdrant_client.query_points(
        collection_name=collection_name,
        prefetch=[Prefetch(vector=embedded_query, limit=5)],
        limit=5,
        with_payload=True
    )

    return [hit.payload['text_chunk'] for hit in search_result.points]

def generate_answer(query: str, context_chunks: list[str], from_selected_text: bool = False):
    """
    Generate an answer using OpenAI based on a query and context.
    """
    context = "\n".join(context_chunks)
    if from_selected_text:
        prompt = f"Based on the following selected text, answer the query.\n\nSelected Text:\n{context}\n\nQuery: {query}\n\nAnswer:"
    else:
        prompt = f"Based on the following context from the book, answer the query.\n\nContext:\n{context}\n\nQuery: {query}\n\nAnswer:"

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that answers queries based on the provided context."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message['content']
