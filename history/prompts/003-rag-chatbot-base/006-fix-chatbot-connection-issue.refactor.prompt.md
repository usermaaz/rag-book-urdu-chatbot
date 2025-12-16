---
id: 006
title: Fix Chatbot Connection Issue
stage: refactor
date: 2025-12-13
surface: agent
model: gemini-pro
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Fix chatbot connection issue in a Docusaurus + FastAPI RAG project. Problem: Chatbot UI loads but always returns: "Sorry, I am having trouble connecting. Please try again later." Context: - Frontend: Docusaurus (localhost:3000) - Backend: FastAPI (127.0.0.1:8000) - Endpoint: POST /api/v1/chat - Frontend fetch currently uses a relative URL - CORS is not correctly configured Tasks: 1. Update frontend Chatbot component to call: http://127.0.0.1:8000/api/v1/chat 2. Ensure request uses POST with JSON body: { message, session_id } 3. Add proper CORS middleware in FastAPI allowing localhost:3000 4. Do not change UI or styling 5. Do not add new features Constraints: - Modify only necessary files - Follow best practices - Keep code minimal and clean Success Criteria: - Chatbot sends request successfully - Backend receives request - Chatbot displays response - No browser CORS or network errors
labels: [rag, chatbot, fix, frontend, backend, cors]
links:
  spec: specs/003-rag-chatbot-base/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - book/src/components/Chatbot/index.tsx
  - api/src/schemas.py
  - api/src/crud.py
  - api/src/main.py
tests:
  - null
---

## Prompt

/sp.implement Fix chatbot connection issue in a Docusaurus + FastAPI RAG project. Problem: Chatbot UI loads but always returns: "Sorry, I am having trouble connecting. Please try again later." Context: - Frontend: Docusaurus (localhost:3000) - Backend: FastAPI (127.0.0.1:8000) - Endpoint: POST /api/v1/chat - Frontend fetch currently uses a relative URL - CORS is not correctly configured Tasks: 1. Update frontend Chatbot component to call: http://127.0.0.1:8000/api/v1/chat 2. Ensure request uses POST with JSON body: { message, session_id } 3. Add proper CORS middleware in FastAPI allowing localhost:3000 4. Do not change UI or styling 5. Do not add new features Constraints: - Modify only necessary files - Follow best practices - Keep code minimal and clean Success Criteria: - Chatbot sends request successfully - Backend receives request - Chatbot displays response - No browser CORS or network errors

## Response snapshot

The frontend and backend components of the RAG Chatbot have been updated to resolve connection issues, including CORS configuration and payload alignment.

## Outcome

- ✅ Impact: The chatbot frontend and backend are now correctly configured for communication, resolving the connection issues.
- 🧪 Tests: No specific tests were added for this fix. Manual testing of the chatbot UI is required.
- 📁 Files: Modified `book/src/components/Chatbot/index.tsx`, `api/src/schemas.py`, `api/src/crud.py`, and `api/src/main.py`.
- 🔁 Next prompts: The Base RAG Chatbot should now be fully functional for testing.
- 🧠 Reflection: Successfully implemented the required changes on both frontend and backend to resolve the chatbot connection issue, including CORS configuration and payload alignment.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
