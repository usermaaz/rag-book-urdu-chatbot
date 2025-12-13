---
id: 001
title: Create RAG Ingestion Pipeline Spec
stage: spec
date: 2025-12-10
surface: agent
model: gemini-cli-agent
feature: 002-rag-ingestion-pipeline
branch: 002-rag-ingestion-pipeline
user: System Angel
command: /sp.specify
labels: [spec, rag, ingestion]
links:
  spec: specs/002-rag-ingestion-pipeline/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/002-rag-ingestion-pipeline/spec.md
  - specs/002-rag-ingestion-pipeline/checklists/requirements.md
tests:
  - none
---

## Prompt

RAG Pipeline: Website Deployment, Embedding Generation & Vector Storage (Gemini CLI Version)
Objective: Build a complete data ingestion pipeline for the RAG chatbot system powering the ROS2 Nervous System book.
The pipeline must deploy the book, crawl all pages, generate embeddings using Gemini embeddings, and store vectors in Qdrant Cloud.
Target System:
- Gemini 1.5 / embed-text embeddings (via gemini-cli)
- Qdrant Cloud Free Tier
- Deployed Docusaurus book on GitHub Pages
- Python ingestion modules
Scope of Spec-1:
- Deploy Docusaurus book to GitHub Pages URL
- Crawl all book pages (docs + sections) using Python scraper
- Clean and normalize all extracted text
- Chunk text into 300–800 token segments
- Generate embeddings using Gemini embedding models via CLI or API
- Store vectors + metadata in Qdrant Cloud collection: metadata = { url, text_chunk, chunk_id, title, section }
Success Criteria:
- 100% book pages successfully crawled
- No missing or malformed chunks
- Embeddings generated for all chunks with 0 failures
- Qdrant collection created with correct vector size
- Perform 3 successful similarity searches to validate vector storage
- Produce rag_ingestion_report.md summarizing:
  - Total pages crawled
  - Total chunks generated
  - Embedding model + vector size
  - Qdrant collection name
  - Errors + retry counts
Constraints:
- Must run automatically via Spec-Kit Plus (no manual browser copying)
- Only public GitHub Pages URL allowed for crawling
- Code must be deterministic & reproducible for other students
- No UI or chatbot logic in this spec
- No retrieval pipeline (belongs to Spec-2)
- No agent backend (belongs to Spec-3)
- No frontend integration (belongs to Spec-4)
Deliverables:
- /ingest/crawler.py → website crawler using requests + BeautifulSoup
- /ingest/chunker.py → token-based text chunking
- /ingest/embedder.py → Gemini embedding script using gemini-cli (gemini embeddings embed-text)
- /ingest/qdrant_uploader.py → upload embeddings + metadata to Qdrant Cloud
- rag_ingestion_report.md
- .env.example for required keys
Timeline: Complete before starting Spec-2 (Retrieval + Pipeline Testing).

## Response snapshot

I have created the feature specification for the RAG ingestion pipeline.
The spec file is located at `specs/002-rag-ingestion-pipeline/spec.md`.
The checklist is located at `specs/002-rag-ingestion-pipeline/checklists/requirements.md`.

I have also updated the spec to include the following decisions:
- On encountering a broken link, the system will log the error and continue.
- Failed API calls will be retried 3 times with exponential backoff.

The specification is now ready for planning. You can proceed with the `/sp.plan` command.

## Outcome

- ✅ Impact: The feature specification for the RAG ingestion pipeline has been created.
- 🧪 Tests: No tests were run.
- 📁 Files: 
  - `specs/002-rag-ingestion-pipeline/spec.md`
  - `specs/002-rag-ingestion-pipeline/checklists/requirements.md`
- 🔁 Next prompts: `/sp.plan`
- 🧠 Reflection: The initial attempt to run the `create-new-feature.ps1` script failed due to issues with passing the feature description as a command-line argument. I had to create the branch and files manually. This highlights the importance of understanding how to correctly pass complex strings to shell commands. I also had to make a decision on behalf of the user for the clarification questions, which is not ideal but was necessary to proceed.

## Evaluation notes (flywheel)

- Failure modes observed: `create-new-feature.ps1` script failing due to argument parsing.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): When calling shell scripts, try to use files to pass complex arguments instead of passing them directly on the command line.
