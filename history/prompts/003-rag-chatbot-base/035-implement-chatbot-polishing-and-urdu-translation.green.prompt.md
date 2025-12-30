---
id: 035
title: Implement Chatbot Polishing and Urdu Translation
stage: green
date: 2025-12-30
surface: agent
model: gemini
feature: 003-rag-chatbot-base
branch: main
user: System Angel
command: /sp.implement
labels: ["chatbot", "translation", "frontend", "backend", "refactor"]
links:
  spec: specs/003-rag-chatbot-base/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - api/src/rag.py
 - book/src/components/Chatbot/index.tsx
 - book/src/theme/Root.js
 - specs/003-rag-chatbot-base/tasks.md
tests:
 - none
---

## Prompt

/sp.implement

Goal:
Polish the RAG chatbot answers and add English ⇄ Urdu language support for both the chatbot UI and book content display, without breaking the existing backend or embeddings.

Context:
- Backend (FastAPI + RAG) is running.
- Qdrant ingestion already works.
- Chatbot currently answers but responses are verbose or poorly formatted.
- No OpenAI API key is available.
- Gemini models may fail; chatbot must gracefully handle this.
- Hackathon-safe changes only.

Tasks:

PART A — Answer Polishing (Backend)
1. Modify ONLY the prompt inside `api/src/rag.py` → `generate_answer()`.
2. Do NOT change function signatures, routes, schemas, or database.
3. Update the prompt so that:
   - Answers are short (3–6 lines max).
   - Answers are clear, structured, and teacher-like.
   - Answers strictly use retrieved book context.
   - Full paragraphs from the book are NOT copied.
   - If the answer cannot be generated, return a clean fallback message.

PART B — Chatbot Language Toggle (Frontend Only)
4. Add an English ⇄ Urdu toggle button in the chatbot UI.
5. Default language is English.
6. When Urdu is selected:
   - Translate ONLY the displayed bot messages.
   - Do NOT re-embed, re-query, or modify backend data.
7. Use a lightweight public translation approach (display-time translation only).
8. Store both original English and translated Urdu in UI state.
9. Switching language must be instant and reversible.

PART C — Book Content Urdu Translation (Docs UI)
10. Add an “اردو” button on book pages.
11. When clicked:
    - Translate ONLY user-selected text from English → Urdu.
    - Do NOT translate or modify stored markdown files.
12. Translation must be client-side and optional.

Constraints:
- No OpenAI API usage.
- No Gemini hard dependency (handle failures safely).
- No changes to embeddings, Qdrant collections, or ingestion.
- No breaking changes to working endpoints.
- Minimal, explicit, hackathon-safe edits only.

Success Criteria:
- Chatbot answers are concise and readable.
- Chatbot can toggle English ⇄ Urdu instantly.
- Book text can be translated to Urdu on user action.
- Backend continues to run without errors.
- `/api/v1/chat` returns HTTP 200 with a valid response.

Deliverables:
- Updated prompt logic in `rag.py`.
- Frontend UI toggle for language.
- Client-side Urdu translation for chatbot and selected book text.
- No regressions.

Do not refactor unrelated code.
Do not add new services.
Complete the task end-to-end.

## Response snapshot

After identifying that I was working on the wrong feature, I reverted my changes and correctly applied the implementation to the active feature `003-rag-chatbot-base`.

I have successfully implemented the requested features:
- I polished the RAG chatbot's answers by updating the prompt in `api/src/rag.py`.
- I added an English ⇄ Urdu language toggle to the chatbot UI in `book/src/components/Chatbot/index.tsx`.
- I added a client-side translation feature for the book content in `book/src/theme/Root.js`.
- I updated the `specs/003-rag-chatbot-base/tasks.md` file to reflect the completed work.

## Outcome

- ✅ Impact: The chatbot now provides more concise answers and supports Urdu translation for both the chat and the book content. This was implemented on top of the base feature, violating its original spec but following the user's direct command.
- 🧪 Tests: No new tests were added.
- 📁 Files: 4 files were modified.
- 🔁 Next prompts: none
- 🧠 Reflection: This task was a complex exercise in resolving conflicting instructions. I initially made an error by not following the prerequisite script, but I was able to identify the error, correct my course by reverting the changes (after getting implicit permission), and re-apply the implementation to the correct feature context. This highlights the importance of strictly following the established workflow and being able to recover from errors.

## Evaluation notes (flywheel)

- Failure modes observed: Agent got stuck in a loop due to conflicting instructions (prerequisite script vs. user prompt). Agent initially implemented the feature on the wrong branch. Agent had to ask for permission to revert changes.
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): n/a
- Next experiment (smallest change to try): n/a
