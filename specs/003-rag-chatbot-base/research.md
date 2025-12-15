# Research: RAG Chatbot (Base Implementation)

## 1. Database for Chat History

**Decision**: Use SQLAlchemy with a local SQLite database file.

**Rationale**: The feature specification for this base implementation explicitly requires using SQLite for local development and simplicity. SQLAlchemy provides a robust and well-documented ORM that works seamlessly with SQLite. This approach allows for a clean separation between the data model and the business logic, and it makes it easy to switch to a different database (like a cloud-hosted PostgreSQL) in the future if needed.

**Alternatives considered**:
-   **Using Python's built-in `sqlite3` module directly**: While this would remove the SQLAlchemy dependency, it would require writing raw SQL queries and manually handling data mapping to and from Python objects. This would make the code more verbose and harder to maintain compared to using an ORM.
-   **In-memory database**: An in-memory database would be even simpler, but it would not persist the chat history between application restarts, which is a desirable feature even for a base implementation.
