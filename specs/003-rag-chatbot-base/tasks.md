# Tasks: RAG Chatbot (Base Implementation)

**Input**: Design documents from `/specs/003-rag-chatbot-base/`

## Phase 1: Setup

- [ ] T001 Create the `api` directory for the FastAPI backend.
- [ ] T002 Create a `requirements.txt` file in `api/requirements.txt` with dependencies: `fastapi`, `uvicorn`, `SQLAlchemy`, `pydantic`, `qdrant-client`, `cohere`, `openai`.
- [ ] T003 Create the directory structure inside `api/src`: `main.py`, `models.py`, `schemas.py`, `dependencies.py`, and `rag.py`.

## Phase 2: Foundational Tasks (Backend)

- [ ] T004 Implement the database models in `api/src/models.py` for the `ChatMessage` entity, using SQLAlchemy and configured for SQLite.
- [ ] T005 Implement the Pydantic schemas in `api/src/schemas.py` for the `ChatMessage` entity.
- [ ] T006 Implement the database connection and session management in `api/src/dependencies.py` for the SQLite database.
- [ ] T007 Set up the main FastAPI application in `api/src/main.py`.

## Phase 3: User Story 1 - Ask Questions about Book Content (Backend)

**Goal**: As a reader, I want to ask questions about the book's content and get answers from a chatbot.

**Independent Test**: The `/api/v1/chat` endpoint returns a relevant answer for a given question.

- [ ] T008 [US1] Implement the RAG logic in `api/src/rag.py` to query Qdrant and generate answers with OpenAI.
- [ ] T009 [US1] Implement the `/api/v1/chat` endpoint in `api/src/main.py`.

## Phase 4: User Story 2 - Get Answers from Selected Text (Backend)

**Goal**: As a reader, I want to select text and ask the chatbot a question about it.

**Independent Test**: The `/api/v1/chat` endpoint returns a relevant answer when provided with `selected_text`.

- [ ] T010 [US2] Extend the `/api/v1/chat` endpoint and RAG logic in `api/src/main.py` and `api/src/rag.py` to handle `selected_text`.

## Phase 5: Frontend Integration

**Goal**: The chatbot UI is visible and usable on all pages of the book.

**Independent Test**: A user can open the chatbot, ask a question, and see the response.

- [ ] T011 [US1, US2] Create the `Chatbot` component in `book/src/components/Chatbot/index.tsx`.
- [ ] T012 [US1, US2] Add styles for the chatbot in `book/src/components/Chatbot/styles.module.css`.
- [ ] T013 [US1, US2] Integrate the chatbot into the Docusaurus site using `book/src/theme/Root.js`.
- [ ] T014 [US1, US2] Implement the frontend logic to call the API and manage chat state in `book/src/components/Chatbot/index.tsx`.

## Phase 6: Polish

- [ ] T015 Add basic error handling to the backend and frontend.
- [ ] T016 Write a simple unit test for the API's root endpoint in `api/tests/test_main.py`.
- [ ] T017 Create a `README.md` for the `api` directory.

## Dependencies & Execution Order

- **Phase 1** must be completed before **Phase 2**.
- **Phase 2** must be completed before subsequent phases.
- **Phase 3 (US1)** and **Phase 5 (Frontend)** can be worked on in parallel after Phase 2.
- **Phase 4 (US2)** depends on **Phase 3 (US1)**.

## Implementation Strategy

1.  **MVP First**: Complete Phase 1, 2, and 3 to get a functional backend API.
2.  **Frontend Integration**: Complete Phase 5 to connect the UI.
3.  **Contextual Answers**: Complete Phase 4.
4.  **Polish**: Complete Phase 6.
