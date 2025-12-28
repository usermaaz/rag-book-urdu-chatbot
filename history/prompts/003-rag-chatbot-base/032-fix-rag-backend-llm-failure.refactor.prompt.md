---
id: 032
title: Fix RAG Backend LLM Failure
stage: refactor
date: 2025-12-13
surface: agent
model: gemini-pro
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Goal: Prevent /api/v1/chat from failing when no LLM API key or model access is available. Problem: The backend crashes with a 404 error when calling Gemini or OpenAI models (e.g. "models/gemini-1.5-flash is not found"). The user does not have valid LLM API keys, but the chat endpoint must still work. Root Cause: The RAG layer assumes a working LLM provider. When the provider is unavailable, an exception is raised instead of returning a fallback response. Tasks: 1. Modify ONLY api/src/rag.py 2. Wrap the LLM call inside generate_answer() with try/except 3. If the LLM call fails: - Return a simple fallback answer using context_chunks - Example: "Based on the book content:\n\n{first 1–2 context chunks}" 4. Do NOT raise exceptions when LLM fails 5. Do NOT require OpenAI or Gemini API keys Constraints: - Backend-only change - Minimal logic - No new dependencies - No frontend changes - Hackathon-safe solution Success Criteria: - POST /api/v1/chat always returns HTTP 200 - No 500 errors - No crashes if LLM provider is unavailable - Frontend receives a readable answer
labels: [gemini, fix, backend, rag, error-handling]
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

/sp.implement Goal: Prevent /api/v1/chat from failing when no LLM API key or model access is available. Problem: The backend crashes with a 404 error when calling Gemini or OpenAI models (e.g. "models/gemini-1.5-flash is not found"). The user does not have valid LLM API keys, but the chat endpoint must still work. Root Cause: The RAG layer assumes a working LLM provider. When the provider is unavailable, an exception is raised instead of returning a fallback response. Tasks: 1. Modify ONLY api/src/rag.py 2. Wrap the LLM call inside generate_answer() with try/except 3. If the LLM call fails: - Return a simple fallback answer using context_chunks - Example: "Based on the book content:\n\n{first 1–2 context chunks}" 4. Do NOT raise exceptions when LLM fails 5. Do NOT require OpenAI or Gemini API keys Constraints: - Backend-only change - Minimal logic - No new dependencies - No frontend changes - Hackathon-safe solution Success Criteria: - POST /api/v1/chat always returns HTTP 200 - No 500 errors - No crashes if LLM provider is unavailable - Frontend receives a readable answer

## Response snapshot

The RAG backend's `generate_answer` function in `api/src/rag.py` has been updated to gracefully handle LLM API failures by returning a context-based fallback response, ensuring the API remains stable even without a working LLM provider.

## Outcome

- ✅ Impact: The RAG backend now gracefully handles LLM failures by returning a fallback response based on context chunks, preventing crashes when LLM API keys are unavailable.
- 🧪 Tests: No specific tests were added for this fix. Manual testing of the chatbot UI is required.
- 📁 Files: Modified `api/src/rag.py`.
- 🔁 Next prompts: The backend is now more robust against LLM provider unavailability.
- 🧠 Reflection: Successfully implemented a robust error handling mechanism for LLM calls in the RAG layer. This ensures that the application remains stable and provides a user-friendly fallback, even if the primary LLM service is unavailable.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
