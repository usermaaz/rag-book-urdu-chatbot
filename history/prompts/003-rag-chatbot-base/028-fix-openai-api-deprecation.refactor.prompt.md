---
id: 028
title: Fix OpenAI API Deprecation
stage: refactor
date: 2025-12-13
surface: agent
model: gemini-pro
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Goal: Fix OpenAI API failure caused by deprecated openai.ChatCompletion usage. Problem: The FastAPI backend crashes with: APIRemovedInV1: You tried to access openai.ChatCompletion, but this is no longer supported in openai>=1.0.0. Root Cause: The OpenAI Python SDK v1 removed openai.ChatCompletion.create(). The project is still using the legacy API. Tasks: 1. Modify ONLY api/src/rag.py. 2. Replace the legacy OpenAI call: - openai.ChatCompletion.create(...) 3. Use the new OpenAI SDK v1 syntax: - from openai import OpenAI - client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) - client.chat.completions.create(...) 4. Keep the function signature of generate_answer() unchanged. 5. Do NOT modify FastAPI routes, schemas, database, Qdrant logic, or frontend code. 6. Do NOT downgrade the openai package. Constraints: - Backend-only change. - Minimal fix. - Compatible with openai >= 1.0.0. - Do not refactor unrelated code. Success Criteria: - POST /api/v1/chat returns HTTP 200. - No APIRemovedInV1 error. - Chatbot returns a valid text answer.
labels: [openai, fix, api, deprecation]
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

/sp.implement Goal: Fix OpenAI API failure caused by deprecated openai.ChatCompletion usage. Problem: The FastAPI backend crashes with: APIRemovedInV1: You tried to access openai.ChatCompletion, but this is no longer supported in openai>=1.0.0. Root Cause: The OpenAI Python SDK v1 removed openai.ChatCompletion.create(). The project is still using the legacy API. Tasks: 1. Modify ONLY api/src/rag.py. 2. Replace the legacy OpenAI call: - openai.ChatCompletion.create(...) 3. Use the new OpenAI SDK v1 syntax: - from openai import OpenAI - client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) - client.chat.completions.create(...) 4. Keep the function signature of generate_answer() unchanged. 5. Do NOT modify FastAPI routes, schemas, database, Qdrant logic, or frontend code. 6. Do NOT downgrade the openai package. Constraints: - Backend-only change. - Minimal fix. - Compatible with openai >= 1.0.0. - Do not refactor unrelated code. Success Criteria: - POST /api/v1/chat returns HTTP 200. - No APIRemovedInV1 error. - Chatbot returns a valid text answer.

## Response snapshot

The `APIRemovedInV1` error in `api/src/rag.py` has been resolved by updating the OpenAI API usage to the new SDK v1 syntax (`client.chat.completions.create`).

## Outcome

- ✅ Impact: The RAG layer has been updated to use the new OpenAI SDK v1 syntax, resolving the `APIRemovedInV1` error.
- 🧪 Tests: No specific tests were added for this fix. Manual testing of the chatbot UI is required.
- 📁 Files: Modified `api/src/rag.py`.
- 🔁 Next prompts: The backend should no longer crash due to deprecated OpenAI API calls.
- 🧠 Reflection: Successfully updated the OpenAI API usage from `ChatCompletion.create` to `client.chat.completions.create`, resolving the `APIRemovedInV1` error and ensuring compatibility with the latest OpenAI SDK.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
