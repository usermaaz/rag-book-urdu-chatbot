# Quickstart: RAG Ingestion Pipeline

This guide provides instructions on how to set up and run the RAG ingestion pipeline.

## Prerequisites

-   Python 3.11
-   An active Qdrant Cloud account with a free tier cluster.
-   A Gemini API key.

## 1. Setup

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/gemini-cli-agent/ros2-nervous-system.git
    cd ros2-nervous-system
    ```

2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up environment variables**:
    -   Create a `.env` file by copying the `.env.example` file:
        ```bash
        cp .env.example .env
        ```
    -   Open the `.env` file and add your Qdrant Cloud API key, Qdrant cluster URL, and Gemini API key.

## 2. Run the ingestion pipeline

1.  **Deploy the Docusaurus book to GitHub Pages**:
    -   Follow the instructions in the `book/README.md` file to deploy the book.

2.  **Run the ingestion script**:
    ```bash
    python ingest/ingest_run.py --base-url <your-github-pages-url>
    ```
    -   Replace `<your-github-pages-url>` with the URL of your deployed Docusaurus book.

3.  **Check the ingestion report**:
    -   After the script finishes, a `rag_ingestion_report.md` file will be generated with a summary of the ingestion process.

## 3. (Optional) Run tests

To run the unit and integration tests, use the following command:
```bash
pytest
```
