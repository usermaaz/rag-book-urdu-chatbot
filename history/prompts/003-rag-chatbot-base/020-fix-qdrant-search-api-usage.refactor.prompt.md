---
id: 020
title: Fix Qdrant Search API Usage
stage: refactor
date: 2025-12-13
surface: agent
model: gemini-pro
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Goal: Fix Qdrant vector search failure by updating deprecated client API usage to the correct query_points method. Problem: The FastAPI backend crashes with AttributeError because rag.py calls qdrant_client.search or qdrant_client.search_points, which do not exist in qdrant-client v1.16+. Root Cause: The Qdrant Python client API changed. Vector search must now be performed using qdrant_client.query_points() instead of deprecated methods. Tasks: 1. Modify only api/src/rag.py. 2. Replace any usage of: - qdrant_client.search - qdrant_client.search_points with qdrant_client.query_points. 3. Use the correct parameters: - collection_name - prefetch or query vector - limit - with_payload=True 4. Do not modify frontend code, schemas, database, or FastAPI routing. 5. Keep the existing function signatures unchanged. Constraints: - Backend-only change. - Minimal and explicit fix. - Must be compatible with qdrant-client v1.16.2. - No refactors outside rag.py. Success Criteria: - POST /api/v1/chat returns HTTP 200. - No AttributeError from QdrantClient. - Relevant chunks are successfully retrieved. - Chatbot displays an actual answer instead of an error message.
labels: [qdrant, fix, api, rag]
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

/sp.implement Goal: Fix Qdrant vector search failure by updating deprecated client API usage to the correct query_points method. Problem: The FastAPI backend crashes with AttributeError because rag.py calls qdrant_client.search or qdrant_client.search_points, which do not exist in qdrant-client v1.16+. Root Cause: The Qdrant Python client API changed. Vector search must now be performed using qdrant_client.query_points() instead of deprecated methods. Tasks: 1. Modify only api/src/rag.py. 2. Replace any usage of: - qdrant_client.search - qdrant_client.search_points with qdrant_client.query_points. 3. Use the correct parameters: - collection_name - prefetch or query vector - limit - with_payload=True 4. Do not modify frontend code, schemas, database, or FastAPI routing. 5. Keep the existing function signatures unchanged. Constraints: - Backend-only change. - Minimal and explicit fix. - Must be compatible with qdrant-client v1.16.2. - No refactors outside rag.py. Success Criteria: - POST /api/v1/chat returns HTTP 200. - No AttributeError from QdrantClient. - Relevant chunks are retrieved successfully. - Chatbot displays an actual answer instead of an error message.

## Response snapshot

The `AttributeError` in the RAG layer has been resolved by updating the Qdrant client API usage from `qdrant_client.search_points` to `qdrant_client.query_points` in `api/src/rag.py`.

## Outcome

- ✅ Impact: The `AttributeError` in the RAG layer has been resolved by updating the `qdrant_client.search` method call to `qdrant_client.query_points`.
- 🧪 Tests: No specific tests were added for this fix. Manual testing of the chatbot UI is required.
- 📁 Files: Modified `api/src/rag.py`.
- 🔁 Next prompts: The backend should no longer crash due to outdated Qdrant API calls when performing vector searches.
- 🧠 Reflection: Successfully identified and fixed an `AttributeError` caused by an outdated Qdrant client API usage. This highlights the importance of keeping track of dependency versions and their corresponding APIs.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
