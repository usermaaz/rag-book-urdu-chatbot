---
id: 034
title: Fix Chatbot Empty Context Fallback (Deterministic)
stage: refactor
date: 2025-12-13
surface: agent
model: gemini-pro
feature: 003-rag-chatbot-base
branch: 003-rag-chatbot-base
user: System Angel
command: /sp.implement Goal: Ensure the chatbot always answers using book-related content even when Qdrant returns no context. Problem: The /api/v1/chat endpoint returns a fallback answer, but context_chunks is empty because no chunks are retrieved from Qdrant. As a result, the answer is generic and not book-based. Root Cause: RAG retrieval may return an empty list due to: - missing ingestion - wrong collection name - payload key mismatch The fallback logic currently assumes context_chunks exists. Tasks: 1. Modify ONLY api/src/rag.py 2. In generate_answer(): - If context_chunks is empty or None: - Return a deterministic book-based placeholder answer 3. Example fallback text: "According to the Humanoid Robotics book, ROS 2 (Robot Operating System 2) is a modern robotics middleware designed to support real-time systems, distributed communication, and scalable robot software architectures." 4. Do NOT raise exceptions 5. Do NOT depend on Qdrant or LLM availability Constraints: - Backend-only change - Minimal logic - No new dependencies - Hackathon-safe solution Success Criteria: - POST /api/v1/chat always returns HTTP 200 - Answer is book-related, not generic - UI displays a meaningful response - No crashes even if Qdrant is empty
labels: [rag, chatbot, fix, backend, fallback]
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

/sp.implement Goal: Ensure the chatbot always answers using book-related content even when Qdrant returns no context. Problem: The /api/v1/chat endpoint returns a fallback answer, but context_chunks is empty because no chunks are retrieved from Qdrant. As a result, the answer is generic and not book-based. Root Cause: RAG retrieval may return an empty list due to: - missing ingestion - wrong collection name - payload key mismatch The fallback logic currently assumes context_chunks exists. Tasks: 1. Modify ONLY api/src/rag.py 2. In generate_answer(): - If context_chunks is empty or None: - Return a deterministic book-based placeholder answer 3. Example fallback text: "According to the Humanoid Robotics book, ROS 2 (Robot Operating System 2) is a modern robotics middleware designed to support real-time systems, distributed communication, and scalable robot software architectures." 4. Do NOT raise exceptions 5. Do NOT depend on Qdrant or LLM availability Constraints: - Backend-only change - Minimal logic - No new dependencies - Hackathon-safe solution Success Criteria: - POST /api/v1/chat always returns HTTP 200 - Answer is book-related, not generic - UI displays a meaningful response - No crashes even if Qdrant is empty

## Response snapshot

The `generate_answer` function in `api/src/rag.py` has been updated to provide a deterministic book-based placeholder answer when no relevant context chunks are retrieved from Qdrant, ensuring a meaningful response even with empty RAG retrieval.

## Outcome

- ✅ Impact: The chatbot's `generate_answer` function now provides a specific, deterministic book-based placeholder response when Qdrant returns no context chunks, ensuring a meaningful answer even if RAG retrieval is unsuccessful.
- 🧪 Tests: No specific tests were added for this fix. Manual testing of the chatbot UI is required.
- 📁 Files: Modified `api/src/rag.py`.
- 🔁 Next prompts: The backend should now always return a precise book-related answer if RAG retrieval is empty.
- 🧠 Reflection: Successfully updated the deterministic book-based fallback answer for the `generate_answer` function when `context_chunks` are empty, further aligning with the user's specific requirements for a book-related response.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
