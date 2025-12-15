# Implementation Plan: RAG Chatbot (Base Implementation)

**Branch**: `003-rag-chatbot-base` | **Date**: 2025-12-13 | **Spec**: [./spec.md](./spec.md)
**Input**: Feature specification from `specs/003-rag-chatbot-base/spec.md`

## Summary

This plan outlines the implementation of a minimal, stable RAG chatbot integrated into the book. The backend will be a FastAPI application using a local SQLite database for chat history. It will connect to Qdrant Cloud for vector search and use Cohere and OpenAI for embeddings and answer generation. The frontend will be a React component embedded in the Docusaurus site. This version will not include user authentication.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: FastAPI, Uvicorn, SQLAlchemy, Qdrant-client, Cohere, OpenAI
**Storage**: SQLite (for chat history), Qdrant Cloud (for vectors)
**Testing**: pytest
**Target Platform**: Local development machine
**Project Type**: Web application (backend API and frontend component)
**Performance Goals**: Average response time for answers is under 5 seconds.
**Constraints**: No authentication, no Postgres-specific features.
**Scale/Scope**: Single user, local development focus.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **I. Spec-Kit Plus Workflows**: PASS
- **II. Content and Code Correctness**: PASS
- **III. AI-Native Development**: PASS
- **IV. Project Modularity and Reproducibility**: PASS
- **V. Publication and Deployment**: PASS
- **VI. RAG Chatbot Architecture**: **VIOLATION (Justified)** - This base implementation uses SQLite and no authentication, which deviates from the full architecture defined in the constitution. This is a temporary, justified deviation to achieve a minimal implementation first.
- **VII. Content Personalization and Translation**: **VIOLATION (Justified)** - Excluded from this base implementation.
- **VIII. Infrastructure and Cost Constraints**: PASS
- **IX. Success Criteria**: **VIOLATION (Justified)** - Signup/Signin is excluded.

## Project Structure

### Documentation (this feature)

```text
specs/003-rag-chatbot-base/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output
```

### Source Code (repository root)

```text
# Web application (backend and frontend)
api/
├── src/
│   ├── main.py
│   ├── models.py
│   ├── schemas.py
│   └── dependencies.py
└── tests/

book/
└── src/
    ├── components/
    │   └── Chatbot/
    │       ├── index.tsx
    │       └── styles.css
    └── theme/
        └── Root.js
```

**Structure Decision**: A web application structure is chosen. The FastAPI backend will be in the `api/` directory. The frontend chatbot component will be in the existing `book/` directory.

## Complexity Tracking
| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Use of SQLite instead of Neon Postgres | To create a minimal, local-first implementation without requiring cloud database setup. | The full cloud setup adds complexity not needed for this base feature. |
| No authentication | To focus on the core RAG functionality first. | Implementing authentication is a separate user story. |
| No personalization/translation | To keep the scope of this base implementation focused. | These are bonus features to be added later. |

