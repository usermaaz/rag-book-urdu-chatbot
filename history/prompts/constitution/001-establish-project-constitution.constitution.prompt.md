---
id: 001
title: Establish Project Constitution
stage: constitution
date: 2025-12-07
surface: agent
model: gemini
feature: none
branch: main
user: System Angel
command: /sp.constitution
labels: [constitution, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

/sp.constitution Project: AI-Native Book + RAG Chatbot (GIAIC Hackathon)

Core principles:
- Follow Spec-Kit Plus workflows strictly.
- Produce clear, accurate, beginner-friendly explanations of all technical topics.
- Maintain correctness for all code used in Docusaurus, FastAPI, Qdrant, Neon, ChatKit, and OpenAI Agents.
- Use AI-native development practices (Claude Code + reusable subagents + skills).
- Keep the entire project modular, reproducible, and easy to build on a normal laptop.

Key standards:
- Book must be created using Spec-Kit Plus and published using Docusaurus → GitHub Pages.
- Integrated RAG chatbot must use:
  - OpenAI Agents / ChatKit SDKs
  - FastAPI backend
  - Qdrant Cloud (free tier) for vector search
  - Neon Serverless Postgres for storage and auth
- Chatbot must answer:
  - Full-book questions
  - Selected-text-only questions
- Signup/Signin must be implemented using Better-Auth with user background questions.
- Content must be structured so personalization and Urdu translation can be applied per chapter.
- All decisions must align with the final specification.

Constraints:
- Must run entirely on free-tier infrastructure and API keys.
- Must be buildable within hackathon time and on normal laptop hardware.
- All content must be generated inside the Spec-Kit Plus architecture (spec → plan → tasks).
- No paid infrastructure allowed.

Success criteria:
- Book builds successfully locally using Docusaurus.
- Deployment to GitHub Pages works without errors.
- RAG chatbot fully functional and accurate.
- Selected-text query mode works reliably.
- Signup/Signin with Better-Auth + Neon works.
- Per-chapter personalization button functions correctly.
- Urdu translation button functions correctly.
- Subagents + Agent Skills implemented for additional intelligence and automation.

Bonus:
- Up to 150 extra points total for:
  - Claude Code Subagents
  - Reusable Agent Skills
  - Signup/Signin + personalization
  - Urdu translation system

## Response snapshot

I have created the project constitution at `.specify/memory/constitution.md` based on your input. The constitution is version 1.0.0.

## Outcome

- ✅ Impact: Established the project's foundational principles and standards.
- 🧪 Tests: No tests were run.
- 📁 Files: 
  - `C:\Users\System Angel\OneDrive\Desktop\hackathon1\.specify\memory\constitution.md` (created)
  - `C:\Users\System Angel\OneDrive\Desktop\hackathon1\history\prompts\constitution\001-establish-project-constitution.constitution.prompt.md` (created)
- 🔁 Next prompts: The user may want to proceed with creating a spec or plan.
- 🧠 Reflection: The process of creating the constitution and the PHR was successful. The initial instructions were followed, including the fallback for PHR creation on a non-bash system.

## Evaluation notes (flywheel)

- Failure modes observed: None.
- Graders run and results (PASS/FAIL): None.
- Prompt variant (if applicable): None.
- Next experiment (smallest change to try): None.
