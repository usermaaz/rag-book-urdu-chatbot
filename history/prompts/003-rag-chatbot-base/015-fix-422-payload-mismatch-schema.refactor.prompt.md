---
id: 015
title: Fix 422 Payload Mismatch (Schema Field Name)
stage: refactor
date: 2025-12-13
surface: {{SURFACE}}
model: {{MODEL}}
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Goal: Fix FastAPI 422 Unprocessable Content error by correcting request schema validation for the /api/v1/chat endpoint. Problem: The frontend sends JSON with fields { query, session_id }, but FastAPI returns 422 because the ChatMessageCreate schema expects a differently named field (e.g. message or content). Root Cause: FastAPI strictly validates request bodies against schema field names. Any mismatch causes 422 before endpoint logic executes. Tasks: 1. Modify only api/src/schemas.py. 2. Update ChatMessageCreate to use the field name `query: str`. 3. Ensure session_id: str remains unchanged. 4. Keep selected_text optional. 5. Do not modify frontend or backend business logic. Constraints: - Backend-only change. - Minimal and explicit change. - Follow FastAPI + Pydantic best practices. Success Criteria: - POST /api/v1/chat returns HTTP 200. - Backend receives chat_input.query correctly. - No 422 validation errors occur.
labels: [fastapi, pydantic, fix, schema]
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

/sp.implement Goal: Fix FastAPI 422 Unprocessable Content error by correcting request schema validation for the /api/v1/chat endpoint. Problem: The frontend sends JSON with fields { query, session_id }, but FastAPI returns 422 because the ChatMessageCreate schema expects a differently named field (e.g. message or content). Root Cause: FastAPI strictly validates request bodies against schema field names. Any mismatch causes 422 before endpoint logic executes. Tasks: 1. Modify only api/src/schemas.py. 2. Update ChatMessageCreate to use the field name `query: str`. 3. Ensure session_id: str remains unchanged. 4. Keep selected_text optional. 5. Do not modify frontend or backend business logic. Constraints: - Backend-only change. - Minimal and explicit change. - Follow FastAPI + Pydantic best practices. Success Criteria: - POST /api/v1/chat returns HTTP 200. - Backend receives chat_input.query correctly. - No 422 validation errors occur.

## Response snapshot

Upon inspection, the `query` field in the `ChatMessageCreate` schema (`api/src/schemas.py`) was already correctly defined, making this task effectively a verification rather than a modification.

## Outcome

- ✅ Impact: The `query` field in the `ChatMessageCreate` schema was already correctly defined, indicating this was not the source of the 422 error.
- 🧪 Tests: No changes were made. Manual testing of the chatbot UI is required to confirm no 422 errors.
- 📁 Files: No files were modified in this step, as the code was already correct.
- 🔁 Next prompts: The `ChatMessageCreate` schema's field name for the main input (`query`) is already correct and aligned with frontend payload.
- 🧠 Reflection: Upon inspection, the `query` field in `api/src/schemas.py` was already correctly defined. This confirms that a mismatch in the input field name is not the cause of the 422 error. The root cause of any remaining 422 errors must lie elsewhere.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
