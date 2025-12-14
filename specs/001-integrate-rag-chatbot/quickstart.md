# Quickstart: Integrated RAG Chatbot

This guide provides instructions on how to set up and run the Integrated RAG Chatbot.

## Prerequisites

-   Python 3.11
-   Node.js and yarn
-   An active Qdrant Cloud account with a free tier cluster.
-   A Neon Serverless Postgres database.
-   An OpenAI API key.
-   A Better-Auth account.
-   A Cohere API key.

## 1. Setup Backend (FastAPI)

1.  **Navigate to the `api` directory**:
    ```bash
    cd api
    ```

2.  **Install Python dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up environment variables**:
    -   Create a `.env` file in the `api` directory.
    -   Add the following variables:
        ```
        DATABASE_URL="your_neon_database_url"
        QDRANT_URL="your_qdrant_url"
        QDRANT_API_KEY="your_qdrant_api_key"
        COHERE_API_KEY="your_cohere_api_key"
        OPENAI_API_KEY="your_openai_api_key"
        BETTER_AUTH_CLIENT_ID="your_better_auth_client_id"
        BETTER_AUTH_CLIENT_SECRET="your_better_auth_client_secret"
        ```

4.  **Run the FastAPI server**:
    ```bash
    uvicorn src.main:app --reload
    ```

## 2. Setup Frontend (Docusaurus)

1.  **Navigate to the `book` directory**:
    ```bash
    cd book
    ```

2.  **Install Node.js dependencies**:
    ```bash
    yarn install
    ```

3.  **Run the Docusaurus development server**:
    ```bash
    yarn start
    ```

## 3. Access the Chatbot

1.  Open your browser and navigate to `http://localhost:3000`.
2.  The chatbot should be visible as a widget on the book's pages.
3.  Sign up or sign in using the Better-Auth interface.
4.  Start asking questions!
