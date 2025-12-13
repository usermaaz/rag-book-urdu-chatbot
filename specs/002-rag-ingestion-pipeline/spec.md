# Feature Specification: RAG Ingestion Pipeline

**Feature Branch**: `002-rag-ingestion-pipeline`
**Created**: 2025-12-10
**Status**: Draft
**Input**: User description: "RAG Pipeline: Website Deployment, Embedding Generation & Vector Storage (Cohere CLI Version) Objective: Build a complete data ingestion pipeline for the RAG chatbot system powering the ROS2 Nervous System book. The pipeline must deploy the book, crawl all pages, generate embeddings using Cohere embeddings, and store vectors in Qdrant Cloud."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Deploy the Book (Priority: P1)

As a developer, I want to deploy the Docusaurus book to GitHub Pages, so that it is publicly accessible for the ingestion pipeline.

**Why this priority**: This is the first step and a prerequisite for the entire ingestion process.

**Independent Test**: The Docusaurus book is successfully deployed and accessible at a public GitHub Pages URL.

**Acceptance Scenarios**:

1.  **Given** a Docusaurus project, **When** the deployment script is run, **Then** the book is built and deployed to the `gh-pages` branch.
2.  **Given** the `gh-pages` branch is updated, **When** I navigate to the GitHub Pages URL, **Then** I can see the deployed Docusaurus book.

---

### User Story 2 - Ingest Book Content (Priority: P2)

As a developer, I want to crawl the deployed book, chunk the content, generate embeddings, and upload them to a vector database, so that the RAG chatbot can use this data.

**Why this priority**: This is the core functionality of the ingestion pipeline.

**Independent Test**: The content of the book is successfully ingested and stored in the vector database.

**Acceptance Scenarios**:

1.  **Given** a deployed Docusaurus book, **When** the ingestion script is run, **Then** all pages of the book are crawled and their content is extracted.
2.  **Given** the extracted content, **When** the ingestion script is run, **Then** the content is chunked into smaller segments.
3.  **Given** the chunked content, **When** the ingestion script is run, **Then** embeddings are generated for each chunk.
4.  **Given** the embeddings, **When** the ingestion script is run, **Then** the embeddings and their corresponding metadata are uploaded to a Qdrant Cloud collection.

---

### User Story 3 - Generate Ingestion Report (Priority: P3)

As a developer, I want to generate a report that summarizes the ingestion process, so that I can verify its successful completion and troubleshoot any issues.

**Why this priority**: This provides visibility into the ingestion process and helps with debugging and monitoring.

**Independent Test**: A markdown report is generated with the specified information.

**Acceptance Scenarios**:

1.  **Given** a completed ingestion process, **When** the reporting script is run, **Then** a markdown file named `rag_ingestion_report.md` is generated.
2.  **Given** the `rag_ingestion_report.md` file, **When** I open it, **Then** I can see the total number of pages crawled, the total number of chunks generated, the embedding model used, the vector size, the Qdrant collection name, and any errors that occurred.

### Edge Cases

-   What happens if the GitHub Pages deployment fails?
-   What happens if the crawler encounters broken links?
-   What happens if the embedding generation fails for some chunks?
-   What happens if the upload to Qdrant Cloud fails?

## Requirements *(mandatory)*

### Functional Requirements

-   **FR-001**: The system MUST deploy the Docusaurus book to a public GitHub Pages URL.
-   **FR-002**: The system MUST crawl all pages of the deployed book.
-   **FR-003**: The system MUST extract the text content from the crawled pages.
-   **FR-004**: The system MUST clean and normalize the extracted text.
-   **FR-005**: The system MUST chunk the text into segments of 300-800 tokens.
-   **FR-006**: The system MUST generate embeddings for each text chunk using the Cohere `embed-english-v3.0` model.
-   **FR-007**: The system MUST store the vectors and their metadata in a Qdrant Cloud collection.
-   **FR-008**: The system MUST generate a markdown report summarizing the ingestion process.
-   **FR-009**: The system MUST be runnable automatically via Spec-Kit Plus.
-   **FR-010**: The system MUST provide an example environment file for required keys, including `COHERE_API_KEY`.
-   **FR-011**: The system MUST log the error and continue on encountering a broken link.
-   **FR-012**: The system MUST retry failed API calls (embedding generation, Qdrant upload) 3 times with exponential backoff.

### Key Entities *(include if feature involves data)*

-   **Book Page**: Represents a single page of the Docusaurus book. Attributes: URL, title, content.
-   **Text Chunk**: Represents a segment of text from a book page. Attributes: chunk_id, text_chunk, metadata.
-   **Vector Embedding**: Represents the vector embedding of a text chunk. Attributes: vector, metadata.
-   **Ingestion Report**: Represents the summary of the ingestion process. Attributes: pages_crawled, chunks_generated, embedding_model, vector_size, qdrant_collection, errors.

## Implementation Notes

- The `ingest/embedder.py` script must be updated to use the Cohere Python SDK:
  ```python
  from cohere import Client
  co = Client(api_key=COHERE_API_KEY)
  result = co.embed(texts=[chunk], model='embed-english-v3.0')
  ```
- The vector size must be dynamically pulled from the returned embedding.

## Success Criteria *(mandatory)*

### Measurable Outcomes

-   **SC-001**: 100% of the book pages are successfully crawled.
-   **SC-002**: 100% of the text chunks have embeddings generated with 0 failures.
-   **SC-003**: At least 3 successful similarity searches can be performed on the Qdrant collection to validate vector storage.
-   **SC-004**: The entire ingestion process can be completed automatically without manual intervention.
