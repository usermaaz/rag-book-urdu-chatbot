from dotenv import load_dotenv
import os
# Load .env from project root
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

import argparse
import datetime
from ingest.crawler import crawl
from ingest.chunker import chunk_pages
from ingest.embedder import generate_embeddings
from ingest.qdrant_uploader import upload_to_qdrant

def generate_report(base_url, pages_crawled, chunks_generated, embedding_model, vector_size, qdrant_collection, errors):
    """
    Generates a report of the ingestion process.
    """
    with open('rag_ingestion_report.md.template', 'r') as f:
        template = f.read()

    report = template.replace('{{DATE}}', str(datetime.date.today()))
    report = report.replace('{{BASE_URL}}', base_url)
    report = report.replace('{{PAGES_CRAWLED}}', str(pages_crawled))
    report = report.replace('{{CHUNKS_GENERATED}}', str(chunks_generated))
    report = report.replace('{{EMBEDDING_MODEL}}', embedding_model)
    report = report.replace('{{VECTOR_SIZE}}', str(vector_size))
    report = report.replace('{{QDRANT_COLLECTION}}', qdrant_collection)
    report = report.replace('{{ERRORS}}', str(errors))

    with open('rag_ingestion_report.md', 'w') as f:
        f.write(report)

def generate_collection_name(url):
    """
    Generates a Qdrant collection name from a URL.
    """
    # remove protocol and trailing slash
    name = url.replace("https://", "").replace("http://", "").rstrip("/")
    # replace special characters with dashes
    name = name.replace("/", "-").replace(".", "-").replace("_", "-")
    return name

def run_ingestion(base_url):
    """
    Runs the entire ingestion pipeline.

    Args:
        base_url: The base URL of the Docusaurus book.
    """
    errors = []

    # 1. Crawl the book
    print("Crawling the book...")
    crawled_pages = crawl(base_url)
    print(f"Crawled {len(crawled_pages)} pages.")

    # 2. Chunk the content
    print("Chunking the content...")
    chunked_pages = chunk_pages(crawled_pages)
    print(f"Generated {len(chunked_pages)} chunks.")

    # 3. Generate embeddings
    print("Generating embeddings...")
    embeddings = generate_embeddings(chunked_pages)
    print(f"Generated {len(embeddings)} embeddings.")

    # 4. Upload to Qdrant
    print("Uploading to Qdrant...")
    collection_name = generate_collection_name(base_url)
    upload_to_qdrant(embeddings, collection_name)

    # 5. Generate report
    print("Generating report...")
    embedding_model = 'embed-english-v3.0'
    vector_size = len(embeddings[0]['vector']) if embeddings else 0
    generate_report(base_url, len(crawled_pages), len(chunked_pages), embedding_model, vector_size, collection_name, errors)

    print("Ingestion pipeline completed successfully.")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Run the RAG ingestion pipeline.')
    parser.add_argument('--base-url', required=True, help='The base URL of the Docusaurus book.')
    args = parser.parse_args()

    run_ingestion(args.base_url)