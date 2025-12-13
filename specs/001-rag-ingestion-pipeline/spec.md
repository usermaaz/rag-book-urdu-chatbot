# Feature Specification: RAG Ingestion Pipeline

**Feature Branch**: `001-rag-ingestion-pipeline`  
**Created**: 2025-12-10
**Status**: Draft  
**Input**: User description: "RAG Pipeline: Website Deployment, Embedding Generation & Vector Storage (Gemini CLI Version) Objective: Build a complete data ingestion pipeline for the RAG chatbot system powering the ROS2 Nervous System book. The pipeline must deploy the book, crawl all pages, generate embeddings using Gemini embeddings, and store vectors in Qdrant Cloud. Target System: - Gemini 1.5 / embed-text embeddings (via gemini-cli) - Qdrant Cloud Free Tier - Deployed Docusaurus book on GitHub Pages - Python ingestion modules Scope of Spec-1: - Deploy Docusaurus book to GitHub Pages URL - Crawl all book pages (docs + sections) using Python scraper - Clean and normalize all extracted text - Chunk text into 300–800 token segments - Generate embeddings using Gemini embedding models via CLI or API - Store vectors + metadata in Qdrant Cloud collection: metadata = { url, text_chunk, chunk_id, title, section } Success Criteria: - 100% book pages successfully crawled - No missing or malformed chunks - Embeddings generated for all chunks with 0 failures - Qdrant collection created with correct vector size - Perform 3 successful similarity searches to validate vector storage - Produce rag_ingestion_report.md summarizing: - Total pages crawled - Total chunks generated - Embedding model + vector size - Qdrant collection name - Errors + retry counts Constraints: - Must run automatically via Spec-Kit Plus (no manual browser copying) - Only public GitHub Pages URL allowed for crawling - Code must be deterministic & reproducible for other students - No UI or chatbot logic in this spec - No retrieval pipeline (belongs to Spec-2) - No agent backend (belongs to Spec-3) - No frontend integration (belongs to Spec-4) Deliverables: - /ingest/crawler.py → website crawler using requests + BeautifulSoup - /ingest/chunker.py → token-based text chunking - /ingest/embedder.py → Gemini embedding script using gemini-cli (gemini embeddings embed-text) - /ingest/qdrant_uploader.py → upload embeddings + metadata to Qdrant Cloud - rag_ingestion_report.md - .env.example for required keys Timeline: Complete before starting Spec-2 (Retrieval + Pipeline Testing)."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Deploy Docusaurus Book (Priority: P1)

As a developer, I want to automatically deploy the Docusaurus book to a public GitHub Pages URL so that it is accessible for crawling.

**Why this priority**: The book must be publicly available before any crawling or ingestion can begin.

**Independent Test**: The GitHub Pages URL for the book is live and serves the latest version of the content.

**Acceptance Scenarios**:

1. **Given** the Docusaurus book source code, **When** the deployment script is run, **Then** the book is built and deployed to the configured GitHub Pages URL.

---

### User Story 2 - Crawl and Chunk Content (Priority: P2)

As a developer, I want to crawl all the pages of the deployed book, extract the text content, and chunk it into appropriately sized segments.

**Why this priority**: The content must be extracted and prepared before embeddings can be generated.

**Independent Test**: A set of text files or in-memory objects are created, each containing a chunk of text between 300 and 800 tokens.

**Acceptance Scenarios**:

1. **Given** a deployed book URL, **When** the crawler is run, **Then** all pages are successfully crawled and their text content is extracted.
2. **Given** the extracted text content, **When** the chunker is run, **Then** the text is split into chunks of 300-800 tokens.

---

### User Story 3 - Generate Embeddings (Priority: P3)

As a developer, I want to generate embeddings for each text chunk using a Gemini embedding model.

**Why this priority**: The text chunks need to be converted into vector embeddings for similarity search.

**Independent Test**: For each text chunk, a corresponding vector embedding is generated and stored.

**Acceptance Scenarios**:

1. **Given** a set of text chunks, **When** the embedder script is run, **Then** an embedding is generated for each chunk with zero failures.

---

### User Story 4 - Upload to Qdrant (Priority: P4)

As a developer, I want to upload the generated embeddings and their metadata to a Qdrant Cloud collection.

**Why this priority**: The embeddings must be stored in a vector database to be used by the RAG system.

**Independent Test**: A Qdrant collection is created and populated with the embeddings and metadata.

**Acceptance Scenarios**:

1. **Given** a set of embeddings and metadata, **When** the uploader script is run, **Then** a new Qdrant collection is created with the correct vector size and populated with the data.
2. **Given** the populated Qdrant collection, **When** three different similarity searches are performed, **Then** all three searches return successful results.

---

### User Story 5 - Generate Ingestion Report (Priority: P5)

As a developer, I want a report to be generated that summarizes the results of the ingestion process.

**Why this priority**: The report is needed to verify the success of the ingestion pipeline and to debug any issues.

**Independent Test**: A markdown file `rag_ingestion_report.md` is created with the specified summary information.

**Acceptance Scenarios**:

1. **Given** a completed ingestion run, **When** the reporting script is run, **Then** `rag_ingestion_report.md` is generated with the total pages crawled, total chunks generated, embedding model info, Qdrant collection name, and any errors.

---

### Edge Cases

- What happens when a page in the book is not found (404)?
- How does the system handle network errors during crawling, embedding generation, or uploading?
- What happens if a text chunk is too large or too small for the embedding model?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST deploy the Docusaurus book to a GitHub Pages URL.
- **FR-002**: System MUST crawl all pages of the deployed book.
- **FR-003**: System MUST clean and normalize all extracted text.
- **FR-004**: System MUST chunk text into 300–800 token segments.
- **FR-005**: System MUST generate embeddings for all chunks using a Gemini embedding model.
- **FR-006**: System MUST store vectors and metadata in a Qdrant Cloud collection.
- **FR-007**: System MUST produce a `rag_ingestion_report.md` file.

### Key Entities *(include if feature involves data)*

- **Vector**: A numerical representation of a text chunk's semantic meaning.
- **Metadata**: Structured information associated with each vector, including the source URL, the original text chunk, a unique chunk ID, the page title, and the section title.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of book pages are successfully crawled.
- **SC-002**: No missing or malformed chunks are generated from the crawled content.
- **SC-003**: Embeddings are generated for 100% of the text chunks with a 0% failure rate.
- **SC-004**: A Qdrant collection is created with a vector size that matches the Gemini embedding model's output.
- **SC-005**: At least three distinct similarity searches on the Qdrant collection return relevant results, validating the integrity of the stored vectors.