# Data Model

This document describes the data model for the "Robotic Nervous System (ROS 2)" book module.

## Book Module

A book module is a collection of chapters that cover a specific topic.

**Fields**:

-   **title**: The title of the module.
-   **chapters**: An ordered list of chapters.

## Chapter

A chapter is a self-contained unit of content within a book module.

**Fields**:

-   **title**: The title of the chapter.
-   **content**: The content of the chapter in Markdown format.
-   **code_examples**: A list of code examples associated with the chapter.

## Code Example

A code example is a runnable piece of code that demonstrates a concept.

**Fields**:

-   **title**: The title of the code example.
-   **description**: A brief description of the code example.
-   **language**: The programming language of the code example (e.g., Python, XML for URDF).
-   **code**: The code itself.
-   **path**: The path to the full code file in the repository.
