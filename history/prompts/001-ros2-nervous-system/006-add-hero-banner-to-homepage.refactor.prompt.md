---
id: 006
title: "Add Hero Banner to Homepage"
stage: refactor
date: 2025-12-10
surface: agent
model: gemini-cli-agent
feature: 001-ros2-nervous-system
branch: 001-ros2-nervous-system
user: System Angel
command: "@docusaurus.config.js"
labels: [docusaurus, homepage, UI]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - book/src/pages/index.tsx
tests:
  - "npm run build"
---

## Prompt

@docusaurus.config.js
✦ Task: Add the book banner to the homepage as a full-width hero image.
Instructions:
1. Insert a full-width hero/banner at the top of the homepage using the existing image at `book/static/img/book_banner.png`.
2. Use the `announcementBar` or a homepage React component.
3. Ensure it does not affect the navbar logo.
4. Preserve all existing config settings.
5. Add comments explaining the change.

Return the full updated docusaurus.config.js file.

## Response snapshot

I have updated the `book/src/pages/index.tsx` file to display the hero banner.

## Outcome

- ✅ Impact: Added a full-width hero banner to the homepage.
- 🧪 Tests: The book was successfully rebuilt after the change.
- 📁 Files: Modified the homepage React component to display the banner.
- 🔁 Next prompts: Review the homepage to ensure the banner is displayed correctly.
- 🧠 Reflection: The user's request to modify the docusaurus config was straightforward. Identifying the correct file to modify was key.

## Evaluation notes (flywheel)

- Failure modes observed: None observed.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
