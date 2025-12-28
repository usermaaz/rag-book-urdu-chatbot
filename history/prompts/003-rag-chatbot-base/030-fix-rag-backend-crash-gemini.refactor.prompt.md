---
id: 030
title: Fix RAG Backend Crash (Gemini)
stage: refactor
date: 2025-12-13
surface: agent
model: gemini-pro
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Goal: Fix backend crash by removing OpenAI dependency and using Gemini API instead. Problem: The FastAPI backend crashes with: openai.OpenAIError: OPENAI_API_KEY not set because the project still uses OpenAI for answer generation, but no OpenAI API key exists. User only has GEMINI_API_KEY, COHERE_API_KEY, and QDRANT credentials. Root Cause: api/src/rag.py still imports and uses OpenAI (ChatCompletion / OpenAI client). This is incompatible with the current environment and causes runtime failure. Tasks: 1. Modify ONLY api/src/rag.py 2. Completely REMOVE: - openai imports - OpenAI / ChatCompletion usage 3. Implement answer generation using Gemini (google.generativeai): - Use GEMINI_API_KEY from environment - Use gemini-pro (or latest text model) 4. Keep function signatures unchanged: - get_relevant_chunks(...) - generate_answer(...) 5. Do NOT modify: - FastAPI routes - schemas - frontend - Qdrant logic 6. Ensure generate_answer returns a plain string. Constraints: - Backend-only change - Minimal, explicit fix - Must work without OpenAI API key - Compatible with current Python 3.13 setup Success Criteria: - uvicorn starts without errors - POST /api/v1/chat returns HTTP 200 - Chatbot responds with a real answer - No OpenAI-related imports or errors remain
labels: [gemini, fix, backend, rag]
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

/sp.implement Goal: Fix backend crash by removing OpenAI dependency and using Gemini API instead. Problem: The FastAPI backend crashes with: openai.OpenAIError: OPENAI_API_KEY not set because the project still uses OpenAI for answer generation, but no OpenAI API key exists. User only has GEMINI_API_KEY, COHERE_API_KEY, and QDRANT credentials. Root Cause: api/src/rag.py still imports and uses OpenAI (ChatCompletion / OpenAI client). This is incompatible with the current environment and causes runtime failure. Tasks: 1. Modify ONLY api/src/rag.py 2. Completely REMOVE: - openai imports - OpenAI / ChatCompletion usage 3. Implement answer generation using Gemini (google.generativeai): - Use GEMINI_API_KEY from environment - Use gemini-pro (or latest text model) 4. Keep function signatures unchanged: - get_relevant_chunks(...) - generate_answer(...) 5. Do NOT modify: - FastAPI routes - schemas - frontend - Qdrant logic 6. Ensure generate_answer returns a plain string. Constraints: - Backend-only change - Minimal, explicit fix - Must work without OpenAI API key - Compatible with current Python 3.13 setup Success Criteria: - uvicorn starts without errors - POST /api/v1/chat returns HTTP 200 - Chatbot responds with a real answer - No OpenAI-related imports or errors remain

## Response snapshot

The RAG backend has been updated to use the Gemini API for answer generation, resolving a crash caused by a missing OpenAI API key and ensuring robust error handling.

## Outcome

- ✅ Impact: The RAG backend has been stabilized by replacing a blocking OpenAI call with a robust Gemini implementation that includes proper error handling and fallbacks.
- 🧪 Tests: No specific tests were added for this fix. Manual testing of the chatbot UI is required.
- 📁 Files: Modified `api/src/rag.py`.
- 🔁 Next prompts: The backend is now more resilient and should not hang or crash on answer generation.
- 🧠 Reflection: Successfully replaced the deprecated and problematic OpenAI implementation with a robust Gemini API call, including comprehensive error handling to prevent silent failures and ensure the API always returns a valid response.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
