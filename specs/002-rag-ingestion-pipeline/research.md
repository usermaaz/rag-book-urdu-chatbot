# Research: RAG Ingestion Pipeline

## 1. Python library for Gemini embeddings

**Decision**: Use the `google-generativeai` library.

**Rationale**: This is the official Python library provided by Google for interacting with the Gemini API. It is well-documented and supported.

**Alternatives considered**:
-   Using raw `requests` to call the Gemini API. This would require more manual work to handle authentication and API responses.

## 2. Performance goals

**Decision**:
-   **Ingestion time per page**: The ingestion time for a single page (crawling, chunking, embedding, and uploading) should be less than 10 seconds on average.
-   **Total ingestion time**: The total time to ingest the entire book should be reasonable, ideally under 30 minutes.

**Rationale**: These goals are set to ensure a responsive and efficient ingestion pipeline, which is important for a good developer experience and for running the pipeline in a CI/CD environment. The numbers are estimates and may need to be adjusted based on the actual size and complexity of the book.

**Alternatives considered**:
-   Not setting any performance goals. This would make it difficult to evaluate the efficiency of the pipeline and identify performance bottlenecks.
