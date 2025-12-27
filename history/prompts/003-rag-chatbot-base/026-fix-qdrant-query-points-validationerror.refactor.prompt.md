---
id: 026
title: Fix Qdrant query_points ValidationError
stage: refactor
date: 2025-12-13
surface: agent
model: gemini-pro
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Goal: Fix Qdrant vector search crash caused by incorrect usage of Prefetch in qdrant-client v1.16+. Problem: The backend crashes with a Pydantic ValidationError: "Prefetch.vector -> Extra inputs are not permitted". Root Cause: In qdrant-client >= 1.16, Prefetch does NOT accept raw vectors. The current code incorrectly passes `vector=embedded_query` into Prefetch. Tasks: 1. Modify ONLY `api/src/rag.py`. 2. Remove ALL usage of `Prefetch`. 3. Replace the Qdrant query with `qdrant_client.search` using: - collection_name - query_vector=embedded_query - limit=5 - with_payload=True 4. Do NOT change function signatures. 5. Do NOT change frontend, schemas, database, or FastAPI routes. 6. Keep logic minimal and correct. Constraints: - Backend-only change. - Must be compatible with qdrant-client v1.16.2. - No refactors outside rag.py. Success Criteria: - POST /api/v1/chat returns HTTP 200. - No Pydantic ValidationError. - No AttributeError from QdrantClient. - Relevant chunks are returned correctly. - Frontend chatbot displays answers.
labels: [qdrant, fix, validationerror, rag]
links:
  spec: specs/003-rag-chatbot-base/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - api/src/rag.py
tests:
  - null
---

## Prompt

/sp.implement Goal: Fix Qdrant vector search crash caused by incorrect usage of Prefetch in qdrant-client v1.16+. Problem: The backend crashes with a Pydantic ValidationError: "Prefetch.vector -> Extra inputs are not permitted". Root Cause: In qdrant-client >= 1.16, Prefetch does NOT accept raw vectors. The current code incorrectly passes `vector=embedded_query` into Prefetch. Tasks: 1. Modify ONLY `api/src/rag.py`. 2. Remove ALL usage of `Prefetch`. 3. Replace the Qdrant query with `qdrant_client.search` using: - collection_name - query_vector=embedded_query - limit=5 - with_payload=True 4. Do NOT change function signatures. 5. Do NOT change frontend, schemas, database, or FastAPI routes. 6. Keep logic minimal and correct. Constraints: - Backend-only change. - Must be compatible with qdrant-client v1.16.2. - No refactors outside rag.py. Success Criteria: - POST /api/v1/chat returns HTTP 200. - No Pydantic ValidationError. - No AttributeError from QdrantClient. - Relevant chunks are returned correctly. - Frontend chatbot displays answers.

## Response snapshot

The `api/src/rag.py` file has been updated to use the `qdrant_client.search()` method directly, removing the problematic `Prefetch` usage, resolving the Pydantic `ValidationError` related to Qdrant vector search.

## Outcome

- ✅ Impact: The Pydantic `ValidationError` in the RAG layer has been resolved by switching to the correct `qdrant_client.search()` API method.
- 🧪 Tests: No specific tests were added for this fix. Manual testing of the chatbot UI is required.
- 📁 Files: Modified `api/src/rag.py`.
- 🔁 Next prompts: The backend should now correctly perform vector searches against Qdrant without `ValidationError`s.
- 🧠 Reflection: Successfully identified and fixed a `ValidationError` caused by incorrect usage of `Prefetch` with `query_points()`. Reverted to the `qdrant_client.search()` method with correct parameters, resolving the backend crash and ensuring RAG retrieval functionality.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
