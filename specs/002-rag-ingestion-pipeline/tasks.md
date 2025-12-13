---
description: "Task list for feature implementation"
---

# Tasks: Dynamically generate Qdrant collection name

**Input**: Design documents from `/specs/002-rag-ingestion-pipeline/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

## Phase 1: User Story 1 - Dynamically generate Qdrant collection name (Priority: P1) 🎯 MVP

**Goal**: Dynamically generate Qdrant collection name based on BOOK_URL to avoid hardcoding and improve flexibility.

**Independent Test**: The ingestion pipeline runs successfully, creating a Qdrant collection with a name derived from the BOOK_URL.

### Implementation for User Story 1

- [x] T001 [US1] Modify ingest/ingest_run.py to generate collection name from BOOK_URL
- [x] T002 [US1] Modify ingest/qdrant_uploader.py to use the generated collection name
- [ ] T003 [US1] Run ingestion pipeline with updated collection name logic

---

## Dependencies & Execution Order

### Phase Dependencies

- **User Story 1 (Phase 1)**: No dependencies - can start immediately

### User Story Dependencies

- **User Story 1 (P1)**: No dependencies on other stories

### Within Each User Story

- Tasks are sequential.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: User Story 1
2. **STOP and VALIDATE**: Test User Story 1 independently
3. Deploy/demo if ready