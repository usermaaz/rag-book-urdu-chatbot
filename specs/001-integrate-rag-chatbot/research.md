# Research: Integrated RAG Chatbot

## 1. Chat UI Integration with Docusaurus

**Decision**: Use Docusaurus's "swizzling" feature to wrap the root of the site with a custom component that includes the chatbot UI from the ChatKit SDK.

**Rationale**: This approach provides the most seamless and integrated user experience. It allows the chatbot to share the same React context as the rest of the Docusaurus site, which is beneficial for managing state (like the selected text). It avoids the styling and cross-origin issues that can arise with iframes.

**Alternatives considered**:
-   **iFrame**: Simpler to implement initially, but it creates a separate browsing context, making it difficult to pass data (like selected text) from the parent page to the chatbot. It can also lead to a clunky user experience with double scrollbars or styling mismatches.
-   **Simple script tag**: This would involve injecting a script that bootstraps the chat UI. This can be difficult to manage, especially with the dependencies of a modern React application, and can pollute the global scope.

## 2. Authentication Flow

**Decision**: Use a token-based (JWT) authentication flow between the React frontend and the FastAPI backend.

**Rationale**: JWTs are a standard and secure way to handle authentication in decoupled architectures. The flow is as follows:
1.  The user signs in/up via the Better-Auth UI on the frontend.
2.  Upon successful authentication, Better-Auth returns a JWT to the frontend.
3.  The frontend stores this JWT securely (e.g., in a secure cookie or local storage).
4.  For every request to the FastAPI backend, the frontend includes the JWT in the `Authorization: Bearer <token>` header.
5.  The FastAPI backend validates the JWT on each request to protect its endpoints.

**Alternatives considered**:
-   **Session/cookie-based authentication**: This is a more traditional, stateful approach. It would require the FastAPI backend to manage user sessions, which adds complexity and is less scalable than a stateless JWT approach. It's also less suited for modern, API-driven applications.
