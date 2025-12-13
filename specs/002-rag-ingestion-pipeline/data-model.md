# Data Model: RAG Ingestion Pipeline

This document describes the data entities used in the RAG ingestion pipeline.

## 1. Book Page

Represents a single page of the Docusaurus book.

-   **`url`**: `string` (The URL of the page)
-   **`title`**: `string` (The title of the page)
-   **`content`**: `string` (The full text content of the page)

## 2. Text Chunk

Represents a segment of text from a book page.

-   **`chunk_id`**: `string` (A unique identifier for the chunk, e.g., a hash of the URL and chunk index)
-   **`text_chunk`**: `string` (The text content of the chunk)
-   **`metadata`**: `object` (Metadata associated with the chunk)
    -   **`url`**: `string` (The URL of the source page)
    -   **`title`**: `string` (The title of the source page)
    -   **`section`**: `string` (The section of the page the chunk belongs to, if available)

## 3. Vector Embedding

Represents the vector embedding of a text chunk, as stored in Qdrant.

-   **`id`**: `string` (The `chunk_id`)
-   **`vector`**: `array` of `float` (The vector embedding)
-   **`payload`**: `object` (The metadata associated with the vector, which is the `Text Chunk` entity)

## 4. Ingestion Report

Represents the summary of the ingestion process.

-   **`pages_crawled`**: `integer` (The total number of pages crawled)
-   **`chunks_generated`**: `integer` (The total number of chunks generated)
-   **`embedding_model`**: `string` (The name of the embedding model used)
-   **`vector_size`**: `integer` (The dimension of the vector embeddings)
-   **`qdrant_collection`**: `string` (The name of the Qdrant collection)
-   **`errors`**: `array` of `string` (A list of errors that occurred during the ingestion process)
