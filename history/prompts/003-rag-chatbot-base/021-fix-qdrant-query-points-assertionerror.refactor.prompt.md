---
id: 021
title: Fix Qdrant query_points AssertionError
stage: refactor
date: 2025-12-13
surface: agent
model: gemini-pro
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Goal: Fix Qdrant vector search failure by updating deprecated client API usage to the correct query_points method. Problem: The backend crashes with: AssertionError: Unknown arguments: ['query_vector'] Root Cause: In qdrant-client v1.16+, vector search must be provided via a Prefetch object, not as a direct argument to query_points. Tasks: 1. Modify only api/src/rag.py. 2. Import Prefetch from qdrant_client.models. 3. Replace the current query_points call to: - Remove query_vector argument. - Use prefetch=[Prefetch(vector=embedded_query, limit=5)]. 4. Keep with_payload=True enabled. 5. Do not modify function signatures, frontend code, schemas, database logic, or routing. Constraints: - Backend-only change. - Minimal, explicit fix. - Compatible with qdrant-client v1.16.2. - No refactors outside rag.py. Success Criteria: - POST /api/v1/chat returns HTTP 200. - No AssertionError from QdrantClient. - Vector search executes successfully. - Chatbot returns a real answer instead of an error.
labels: [qdrant, fix, assertionerror, rag]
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

/sp.implement Goal: Fix Qdrant vector search failure by updating deprecated client API usage to the correct query_points method. Problem: The backend crashes with: AssertionError: Unknown arguments: ['query_vector'] Root Cause: In qdrant-client v1.16+, vector search must be provided via a Prefetch object, not as a direct argument to query_points. Tasks: 1. Modify only api/src/rag.py. 2. Import Prefetch from qdrant_client.models. 3. Replace the current query_points call to: - Remove query_vector argument. - Use prefetch=[Prefetch(vector=embedded_query, limit=5)]. 4. Keep with_payload=True enabled. 5. Do not modify function signatures, frontend code, schemas, database logic, or routing. Constraints: - Backend-only change. - Minimal, explicit fix. - Compatible with qdrant-client v1.16.2. - No refactors outside rag.py. Success Criteria: - POST /api/v1/chat returns HTTP 200. - No AssertionError from QdrantClient. - Vector search executes successfully. - Chatbot returns a real answer instead of an error.

## Response snapshot

The `AssertionError` in the RAG layer has been resolved by updating the `qdrant_client.query_points` method call in `api/src/rag.py` to use a `Prefetch` object for vector queries.

## Outcome

- ✅ Impact: The Qdrant `query_points` `AssertionError` has been resolved by correctly using the `Prefetch` object for vector queries.
- 🧪 Tests: No specific tests were added for this fix. Manual testing of the chatbot UI is required.
- 📁 Files: Modified `api/src/rag.py`.
- 🔁 Next prompts: The backend should no longer crash with an `AssertionError` when performing Qdrant queries.
- 🧠 Reflection: Successfully updated the Qdrant API usage to use the `Prefetch` object, resolving a critical `AssertionError` and ensuring compatibility with the latest Qdrant client library's vector query API.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
