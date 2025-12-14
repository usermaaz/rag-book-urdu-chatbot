# Data Model: Integrated RAG Chatbot

This document describes the data entities for the RAG chatbot feature, primarily for user management and chat history.

## 1. User

Represents a user who has signed up or signed in via Better-Auth.

-   **`id`**: `uuid` (Primary Key)
-   **`email`**: `string` (Unique, for login)
-   **`created_at`**: `timestamp`

## 2. Chat Session

Represents a single conversation between a user and the chatbot.

-   **`id`**: `uuid` (Primary Key)
-   **`user_id`**: `uuid` (Foreign Key to `User.id`)
-   **`created_at`**: `timestamp`

## 3. Chat Message

Represents a single message within a chat session.

-   **`id`**: `uuid` (Primary Key)
-   **`session_id`**: `uuid` (Foreign Key to `ChatSession.id`)
-   **`sender`**: `enum` (`user` or `bot`)
-   **`content`**: `text` (The message content)
-   **`created_at`**: `timestamp`
-   **`metadata`**: `jsonb` (Optional, for storing context like `selected_text`)

## Relationships

-   A `User` can have many `ChatSession`s.
-   A `ChatSession` belongs to one `User`.
-   A `ChatSession` can have many `ChatMessage`s.
-   A `ChatMessage` belongs to one `ChatSession`.
