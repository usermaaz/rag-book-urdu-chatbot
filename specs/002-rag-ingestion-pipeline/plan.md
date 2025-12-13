# Implementation Plan: RAG Ingestion Pipeline (Cohere Update)

**Branch**: `002-rag-ingestion-pipeline` | **Date**: 2025-12-11 | **Spec**: [specs/002-rag-ingestion-pipeline/spec.md](./spec.md)
**Input**: Feature specification from `specs/002-rag-ingestion-pipeline/spec.md`

## Summary

This plan updates the RAG ingestion pipeline to use Cohere embeddings instead of Gemini embeddings. The core functionality of crawling, chunking, and uploading to Qdrant remains the same, but the embedding generation step is now handled by the Cohere API.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: `requests`, `beautifulsoup4`, `qdrant-client`, `cohere`
**Storage**: Qdrant Cloud
**Testing**: `pytest`
**Target Platform**: Linux server
**Project Type**: single project
**Performance Goals**: Ingestion time per page < 10s, total ingestion time < 30m
**Constraints**: Must run automatically via Spec-Kit Plus, only public GitHub Pages URL for crawling.
**Scale/Scope**: The entire ROS2 Nervous System book.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Spec-Kit Plus Workflows**: PASS
- **II. Content and Code Correctness**: N/A
- **III. AI-Native Development**: N/A
- **IV. Project Modularity and Reproducibility**: PASS
- **V. Publication and Deployment**: PASS
- **VI. RAG Chatbot Architecture**: PASS
- **VII. Content Personalization and Translation**: N/A
- **VIII. Infrastructure and Cost Constraints**: PASS
- **IX. Success Criteria**: PASS

## Project Structure

### Documentation (this feature)

```text
specs/002-rag-ingestion-pipeline/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
```text
ingest/
├── crawler.py
├── chunker.py
├── embedder.py
├── qdrant_uploader.py
└── ingest_run.py

tests/
├── unit/
│   ├── test_crawler.py
│   └── test_chunker.py
└── integration/
    └── test_ingestion.py

.github/
└── workflows/
    └── ingest.yml

.env.example
rag_ingestion_report.md
```

**Structure Decision**: A single project structure is chosen. The ingestion scripts will be located in the `ingest/` directory, and the tests in the `tests/` directory.

## Complexity Tracking

No violations to justify.