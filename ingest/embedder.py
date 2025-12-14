import os
import cohere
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
def generate_embeddings(chunked_pages):
    """
    Generates embeddings for a list of chunked pages using Cohere.

    Args:
        chunked_pages: A list of dictionaries, where each dictionary contains the URL, chunk ID, and chunk content.

    Returns:
        A list of dictionaries, where each dictionary contains the chunk ID and the vector embedding.
    """
    co = cohere.Client(os.getenv("COHERE_API_KEY"))
    model = 'embed-english-v3.0'

    embeddings = []
    for chunk in chunked_pages:
        try:
            result = co.embed(texts=[chunk['text_chunk']], model=model, input_type='search_document')
            embeddings.append({
                'id': chunk['chunk_id'],
                'vector': result.embeddings[0],
                'payload': chunk
            })
        except Exception as e:
            print(f"Error generating embedding for chunk {chunk['chunk_id']}: {e}")

    return embeddings

if __name__ == '__main__':
    # This script is intended to be used as a module, but we can add a simple CLI for testing.
    print("This script is intended to be used as a module.")