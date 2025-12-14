import os
from qdrant_client import QdrantClient, models
from dotenv import load_dotenv
import os
# Load .env from project root
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

import time
from functools import wraps

def _retry_request(retries=3, backoff=1):
    def deco(f):
        @wraps(f)
        def wrapped(*args, **kwargs):
            last=None
            for i in range(retries):
                try:
                    return f(*args, **kwargs)
                except Exception as e:
                    last=e
                    time.sleep(backoff * (2**i))
            raise last
        return wrapped
    return deco

@_retry_request()
def upload_to_qdrant(embeddings, collection_name):
    """
    Uploads a list of embeddings to a Qdrant Cloud collection.

    Args:
        embeddings: A list of dictionaries, where each dictionary contains the chunk ID, vector embedding, and payload.
        collection_name: The name of the Qdrant collection.
    """
    qdrant_url = os.getenv("QDRANT_URL")
    if qdrant_url and ":6333" in qdrant_url:
        qdrant_url = qdrant_url.replace(":6333", "")

    qdrant_client = QdrantClient(
        url=qdrant_url,
        api_key=os.getenv("QDRANT_API_KEY"),
        check_compatibility=False
    )

    vector_size = len(embeddings[0]['vector']) if embeddings else 1024

    try:
        if qdrant_client.collection_exists(collection_name=collection_name):
            collection_info = qdrant_client.get_collection(collection_name=collection_name)
            existing_vector_size = collection_info.config.params.vectors.size
            if existing_vector_size != vector_size:
                print(f"Vector size mismatch. Deleting collection '{collection_name}' and recreating.")
                qdrant_client.delete_collection(collection_name=collection_name)
                qdrant_client.create_collection(
                    collection_name=collection_name,
                    vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE)
                )
        else:
            qdrant_client.create_collection(
                collection_name=collection_name,
                vectors_config=models.VectorParams(size=vector_size, distance=models.Distance.COSINE)
            )
    except Exception as e:
        print(f"Qdrant collection check/create error: {e}")
        raise

    # Prepare points for upload
    points = [
        models.PointStruct(
            id=embedding['id'],
            vector=embedding['vector'],
            payload=embedding['payload'],
        )
        for embedding in embeddings
    ]

    # Upload points
    qdrant_client.upsert(
        collection_name=collection_name,
        wait=True,
        points=points,
    )
    print(f"Uploaded {len(points)} points to collection '{collection_name}'.")

if __name__ == '__main__':
    # This script is intended to be used as a module, but we can add a simple CLI for testing.
    print("This script is intended to be used as a module.")