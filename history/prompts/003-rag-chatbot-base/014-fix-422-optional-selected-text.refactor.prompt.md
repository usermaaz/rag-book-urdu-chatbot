---
id: 014
title: Fix 422 Unprocessable Content Error (Optional Selected Text)
stage: refactor
date: 2025-12-13
surface: agent
model: gemini-pro
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Goal: Fix FastAPI 422 Unprocessable Content error by correcting request schema validation for the /api/v1/chat endpoint. Problem: The frontend sends only { query, session_id } but FastAPI returns 422 because the request schema (ChatMessageCreate) requires a field `selected_text` that is not always provided. Root Cause: In Pydantic v2, missing required fields cause request validation to fail before the endpoint logic executes. Tasks: 1. Modify only api/src/schemas.py. 2. Update the ChatMessageCreate schema to make `selected_text` optional. 3. Use Optional[str] with a default value of None. 4. Do not modify backend business logic, RAG logic, database logic, or frontend code. Constraints: - Backend-only change. - Minimal and explicit change. - Follow FastAPI + Pydantic best practices. Success Criteria: - POST /api/v1/chat returns HTTP 200 instead of 422. - Backend accepts requests without selected_text. - Chatbot frontend receives valid JSON responses. - No schema validation errors occur.
labels: [fastapi, pydantic, fix, validation]
links:
  spec: specs/003-rag-chatbot-base/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - null
tests:
  - null
---

## Prompt

/sp.implement Goal: Fix FastAPI 422 Unprocessable Content error by correcting request schema validation for the /api/v1/chat endpoint. Problem: The frontend sends only { query, session_id } but FastAPI returns 422 because the request schema (ChatMessageCreate) requires a field `selected_text` that is not always provided. Root Cause: In Pydantic v2, missing required fields cause request validation to fail before the endpoint logic executes. Tasks: 1. Modify only api/src/schemas.py. 2. Update the ChatMessageCreate schema to make `selected_text` optional. 3. Use Optional[str] with a default value of None. 4. Do not modify backend business logic, RAG logic, database logic, or frontend code. Constraints: - Backend-only change. - Minimal and explicit change. - Follow FastAPI + Pydantic best practices. Success Criteria: - POST /api/v1/chat returns HTTP 200 instead of 422. - Backend accepts requests without selected_text. - Chatbot frontend receives valid JSON responses. - No schema validation errors occur.

## Response snapshot

Upon inspection, the `selected_text` field in the `ChatMessageCreate` schema was already optional (`Optional[str] = None`), so no changes were needed to fulfill this request.

## Outcome

- ✅ Impact: The `selected_text` field in the `ChatMessageCreate` schema was already optional, meaning this potential source of 422 errors was already handled.
- 🧪 Tests: No changes were made. Manual testing of the chatbot UI is required to confirm no 422 errors.
- 📁 Files: No files were modified in this step, as the code was already correct.
- 🔁 Next prompts: The current `ChatMessageCreate` schema should not cause 422 errors due to `selected_text`.
- 🧠 Reflection: Upon inspection, the `selected_text` field in `api/src/schemas.py` was already correctly marked as `Optional[str] = None`. Therefore, no changes were needed to fulfill the request, and this is not the cause of any 422 errors.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
