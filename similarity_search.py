import os
from qdrant_client import QdrantClient
from dotenv import load_dotenv
import cohere

load_dotenv()

def search(query_text, collection_name="ros2-nervous-system-book"):
    """
    Performs a similarity search on a Qdrant collection.

    Args:
        query_text: The text to search for.
        collection_name: The name of the Qdrant collection.
    """
    qdrant_client = QdrantClient(
        url=os.getenv("QDRANT_URL"), 
        api_key=os.getenv("QDRANT_API_KEY"),
    )

    co = cohere.Client(os.getenv("COHERE_API_KEY"))
    model = 'embed-english-v3.0'

    try:
        result = co.embed(texts=[query_text], model=model)
        query_vector = result.embeddings[0]

        search_result = qdrant_client.search(
            collection_name=collection_name,
            query_vector=query_vector,
            limit=3,
        )
        print(search_result)
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    search("What are ROS2 services?")
    search("How to model a robot?")
    search("What is a URDF file?")
