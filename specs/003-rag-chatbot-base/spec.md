# Feature Specification: RAG Chatbot (Base + Enhancements)

**Feature Branch**: `003-rag-chatbot-base`  
**Created**: 2025-12-13  
**Status**: Implemented  
**Input**: User description: "RAG Chatbot (Base Implementation Only). Goal: Implement a minimal, stable RAG chatbot integrated into the book. Constraints: Use FastAPI SQLite only (local development) No authentication (anonymous users) No Postgres-only features (no JSONB, no Neon yet) Use Qdrant Cloud Free Tier for vector search RAG must answer questions from the book content RAG must support answering based on user-selected text Focus on correctness, clarity, and hackathon compliance."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Ask Questions about Book Content (Priority: P1)

As a reader, I want to ask questions about the book's content and get answers from a chatbot.

**Why this priority**: This is the core functionality of the chatbot.

**Independent Test**: The chatbot returns a relevant answer when asked a question about the book.

**Acceptance Scenarios**:

1.  **Given** I am on the book's website, **When** I ask the chatbot "What is a URDF?", **Then** I receive an answer based on the book's content that is concise and easy to understand.

---

### User Story 2 - Ask Questions about Selected Text (Priority: P1)

As a reader, I want to select text and ask the chatbot a question about it.

**Why this priority**: This is a key contextual feature of the chatbot.

**Independent Test**: The chatbot returns an answer based on the selected text.

**Acceptance Scenarios**:

1.  **Given** I have selected a paragraph about Gazebo, **When** I ask "What is this?", **Then** the chatbot provides a summary of the selected text.

---

### User Story 3 - Translate Content to Urdu (Priority: P2)

As a reader, I want to be able to see translations of the chatbot's answers and selected text into Urdu.

**Why this priority**: This enhances accessibility for Urdu-speaking readers.

**Independent Test**: The chatbot UI and book pages provide a way to translate content to Urdu.

**Acceptance Scenarios**:

1.  **Given** the chatbot has provided an answer, **When** I toggle the language to Urdu, **Then** the answer is displayed in Urdu.
2.  **Given** I have selected text on a book page, **When** I click the "Urdu" button, **Then** I see the Urdu translation of the selected text.

---

### Edge Cases

-   What happens if the user asks a question unrelated to the book content? (Default: The chatbot should state that it cannot answer).
-   How does the system handle an empty question? (Default: The chatbot should prompt the user to ask a question).

## Requirements *(mandatory)*

### Functional Requirements

-   **FR-001**: The system MUST provide a chatbot interface integrated into the book.
-   **FR-002**: The chatbot MUST accept questions from the user.
-   **FR-003**: The chatbot MUST answer questions based on the book's content.
-   **FR-004**: The chatbot MUST support answering questions based on user-selected text.
-   **FR-005**: The chatbot MUST NOT require user authentication.
-   **FR-006**: The backend MUST use FastAPI and a local SQLite database for chat history.
-   **FR-007**: The chatbot's answers SHOULD be concise (3-6 lines) and clear.
-   **FR-008**: The chatbot UI MUST provide a toggle to switch the display language of bot messages between English and Urdu.
-   **FR-009**: The book interface MUST provide a way to translate user-selected text to Urdu.

### Key Entities *(include if feature involves data)*

-   **ChatMessage**: A record of a message sent by the user or the bot.
    -   `id`: `integer`
    -   `session_id`: `string` (a simple session identifier)
    -   `sender`: `string` ('user' or 'bot')
    -   `content`: `string`
    -   `timestamp`: `datetime`

## Success Criteria *(mandatory)*

### Measurable Outcomes

-   **SC-001**: The chatbot can successfully answer 9 out of 10 test questions based on the book content.
-   **SC-002**: The chatbot UI is visible and usable on all pages of the book.
-   **SC-003**: The chatbot answers are concise and easy to read.
-   **SC-004**: The chatbot UI can be toggled to display messages in Urdu.
-   **SC-005**: Selected text in the book can be translated to Urdu.