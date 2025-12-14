import os
from qdrant_client import QdrantClient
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

def get_relevant_chunks(question: str, collection_name: str, selected_text: str = None):
    """
    Get relevant text chunks from Qdrant based on a question, or use selected_text if provided.
    """
    if selected_text:
        return [selected_text]

    embedded_question = cohere_client.embed(
        texts=[question],
        model='embed-english-v3.0',
        input_type='search_query'
    ).embeddings[0]

    search_result = qdrant_client.search(
        collection_name=collection_name,
        query_vector=embedded_question,
        limit=5
    )

    return [hit.payload['text_chunk'] for hit in search_result]

def generate_answer(question: str, context_chunks: list[str], from_selected_text: bool = False):
    """
    Generate an answer using OpenAI based on a question and context.
    """
    context = "\n".join(context_chunks)
    if from_selected_text:
        prompt = f"Based on the following selected text, answer the question.\n\nSelected Text:\n{context}\n\nQuestion: {question}\n\nAnswer:"
    else:
        prompt = f"Based on the following context from the book, answer the question.\n\nContext:\n{context}\n\nQuestion: {question}\n\nAnswer:"

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant that answers questions based on the provided context."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message['content']
