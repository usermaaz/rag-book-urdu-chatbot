# Tasks: Integrated RAG Chatbot

**Input**: Design documents from `/specs/001-integrate-rag-chatbot/`

## Phase 1: Setup

- [ ] T001 Create the `api` directory for the FastAPI backend.
- [ ] T002 Create a `requirements.txt` file in `api/requirements.txt` with dependencies: `fastapi`, `uvicorn`, `pydantic`, `qdrant-client`, `cohere`, `openai`, `psycopg2-binary`, `better-auth`.
- [ ] T003 Create the directory structure inside `api/src`: `main.py`, `crud.py`, `models.py`, `schemas.py`, `dependencies.py`.

## Phase 2: Foundational Tasks (Backend)

- [ ] T004 Implement the database models in `api/src/models.py` based on `data-model.md`.
- [ ] T005 Implement the Pydantic schemas in `api/src/schemas.py`.
- [ ] T006 Implement the database connection and session management in `api/src/dependencies.py`.
- [ ] T007 Implement the CRUD operations for users and chat history in `api/src/crud.py`.
- [ ] T008 Set up the main FastAPI application in `api/src/main.py`.

## Phase 3: User Story 1 - Ask Questions about Book Content (Backend)

**Goal**: As a reader of the book, I want to ask natural language questions about the book's content and receive accurate answers.

**Independent Test**: The `/api/v1/chat` endpoint can be called with a question and returns a relevant answer.

- [ ] T009 [US1] Implement the `/api/v1/chat` endpoint in `api/src/main.py`.
- [ ] T010 [US1] Implement the logic for querying Qdrant in a new file `api/src/rag.py`.

## Phase 4: User Story 2 - Get Answers from Selected Text (Backend)

**Goal**: As a reader, I want to select a portion of text in the book and ask the chatbot questions specifically about that selected text.

**Independent Test**: The `/api/v1/chat` endpoint can handle the `selected_text` parameter and returns a contextual answer.

- [ ] T011 [US2] Extend the `/api/v1/chat` endpoint in `api/src/main.py` to handle the `selected_text` parameter.
- [ ] T012 [US2] Modify the `api/src/rag.py` to use the `selected_text` as the primary context if it's provided.

## Phase 5: User Story 3 - Seamless Chatbot Integration (Frontend)

**Goal**: As a reader, I want the chatbot to be easily accessible and visually integrated within the published book.

**Independent Test**: The chatbot UI is visible and functional on the Docusaurus site.

- [ ] T013 [US3] Create the `Chatbot` component directory `book/src/components/Chatbot/`.
- [ ] T014 [US3] Implement the basic UI for the chatbot in `book/src/components/Chatbot/index.tsx`.
- [ ] T015 [US3] Implement the styles for the chatbot in `book/src/components/Chatbot/styles.css`.
- [ ] T016 [US3] Use Docusaurus swizzling to wrap the root of the site and render the chatbot component in `book/src/theme/Root.js`.
- [ ] T017 [US3] Implement the frontend logic to call the `/api/v1/chat` endpoint and display the response in `book/src/components/Chatbot/index.tsx`.

## Phase 6: Authentication (Cross-cutting)

- [ ] T018 Implement the Better-Auth integration on the frontend in `book/src/theme/Root.js`.
- [ ] T019 Implement the JWT validation on the FastAPI backend in `api/src/dependencies.py`.
- [ ] T020 Implement the `/api/v1/auth/token` and `/api/v1/users/me` endpoints in `api/src/main.py`.

## Phase 7: Polish & Cross-Cutting Concerns

- [ ] T021 Add error handling to the backend and frontend.
- [ ] T022 Write unit tests for the backend API in the `api/tests` directory.
- [ ] T023 Write documentation for the API.

## Dependencies & Execution Order

- **Phase 1** must be completed before **Phase 2**.
- **Phase 2** must be completed before subsequent phases.
- **Phase 3 (US1)** and **Phase 5 (US3)** can be worked on in parallel after Phase 2.
- **Phase 4 (US2)** depends on **Phase 3 (US1)**.
- **Phase 6** can be worked on in parallel with **Phase 3, 4, and 5**.

## Implementation Strategy

1.  **MVP First**: Complete Phase 1, 2, 3, and the backend parts of Phase 6. This will provide a functional API that can answer questions.
2.  **Frontend Integration**: Complete Phase 5 to integrate the chatbot with the book.
3.  **Advanced Features**: Complete Phase 4.
4.  **Polish**: Complete Phase 7.
