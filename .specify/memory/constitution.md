<!--
---
Sync Impact Report
---
- Version change: none → v1.0.0
- Added sections:
  - Core Principles and Standards
  - Governance
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs: None
-->
# AI-Native Book + RAG Chatbot (GIAIC Hackathon) Constitution

## Core Principles and Standards

### I. Spec-Kit Plus Workflows
- All development MUST strictly follow Spec-Kit Plus workflows (spec → plan → tasks).
- All content MUST be generated inside the Spec-Kit Plus architecture.

### II. Content and Code Correctness
- All technical explanations MUST be clear, accurate, and beginner-friendly.
- All code for Docusaurus, FastAPI, Qdrant, Neon, ChatKit, and OpenAI Agents MUST be correct and maintainable.

### III. AI-Native Development
- Development practices MUST be AI-native, utilizing Claude Code, reusable subagents, and skills.

### IV. Project Modularity and Reproducibility
- The entire project MUST be modular, reproducible, and easy to build on a normal laptop.

### V. Publication and Deployment
- The book MUST be created using Spec-Kit Plus and published to GitHub Pages via Docusaurus.
- The book MUST build successfully locally.
- Deployment to GitHub Pages MUST work without errors.

### VI. RAG Chatbot Architecture
- The integrated RAG chatbot MUST use OpenAI Agents / ChatKit SDKs, a FastAPI backend, Qdrant Cloud (free tier), and Neon Serverless Postgres.
- The chatbot MUST accurately answer questions on the full book and on selected text only.
- Signup/Signin MUST be implemented using Better-Auth with user background questions and Neon for storage.

### VII. Content Personalization and Translation
- Content MUST be structured to allow for per-chapter personalization and Urdu translation.
- The personalization and translation buttons MUST function correctly.

### VIII. Infrastructure and Cost Constraints
- The project MUST run entirely on free-tier infrastructure and API keys.
- No paid infrastructure is allowed.

### IX. Success Criteria
- The RAG chatbot must be fully functional and accurate.
- Selected-text query mode must work reliably.
- Signup/Signin with Better-Auth + Neon must work.
- Subagents and Agent Skills must be implemented for additional intelligence and automation.

## Governance

- This Constitution is the authoritative source of truth for project principles and standards. It supersedes all other practices and verbal agreements.
- All pull requests, reviews, and architectural decisions must verify compliance with this constitution. Any deviation requires a formal amendment.
- Amendments require documentation, team consensus, and an explicit migration plan for existing work.

**Version**: 1.0.0 | **Ratified**: 2025-12-07 | **Last Amended**: 2025-12-07