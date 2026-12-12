# AGENTS.md

## Project Overview
- **Writers' Orchard**: A calm, nature-themed educational writing platform built in phases to counter information overload and strengthen research and writing skills.
- **Current Focus (Phase 0 — NLP Course MVP)**:
  - Core NLP features: topic selection, **Librarian Agent** (retrieves & filters real web resources), persistent **Library** storage per topic, and **Evaluator Agent** (essay comprehension & writing quality feedback).
  - UI: Minimal web UI with the Library and (only after the backend works) a simple clickable 2D Garden view—no 3D/WebGL yet.

## Big Picture & Reference Docs
- **Full Vision (`docs/vision.md`)**: 4-phase roadmap — Phase 0 (NLP Course MVP) -> Phase 1 (CS50x web app) -> Phase 2 (AI Engineering portfolio: live mentoring, RAG, evals, Docker, observability) -> Phase 3 (Charity-driven public launch).
- **Current Spec (`docs/phase0-spec.md`)**: Exact scope, inputs, outputs, and constraints for the active Phase 0 build.
- **Scope Rule**: Keep the architecture modular so Phase 0 code can grow cleanly into Phase 1, but **do not** implement Phase 1–3 features unless explicitly asked. Read `docs/vision.md` only when designing architecture or database schemas.

## Domain Invariant
- **No AI-generated study articles**: Library resources must always be **real, pre-existing external web sources** retrieved and filtered by the agent—never fabricated summaries, synthetic articles, or placeholder URLs.

## Environment
- Language: Python 3.
- Always use the local `.venv` virtual environment (`source .venv/Scripts/activate` in Git Bash). Never install packages into the global Python environment.

## Extensibility & Anti-Lock-In Rules
- **Decoupled layers**: Keep API routes, business logic (services), and database access strictly separated so new features and reward/event hooks can be added without rewriting existing code.
- **No single-user or AI-only shortcuts**: Include stable IDs, timestamps, and `user_id` / ownership fields on core data models even in Phase 0 (using a default user until auth is added).
- **Data-driven, not hardcoded**: Store categories, content types, and garden locations in config or database tables rather than hardcoded conditionals.
- **Additive schema changes**: Design schemas to grow via migrations—never bundle unrelated entities into one giant JSON blob.

## Workflow & Boundaries
- **Plan first**: State which files you will create or edit and wait for approval before making multi-file changes.
- **Stay in scope**: Only modify files directly required for the current task. Do not refactor, clean up, or reformat unrelated code.
- **Ask before**: Installing new dependencies, changing folder structure, or running destructive commands (`rm`, `git reset --hard`, `git push`).
- **Escape hatch**: If a fix fails twice or a requirement is ambiguous, stop and ask instead of guessing or looping.
- **Verify**: Run the relevant script, endpoint, or test to confirm changes work before marking a task complete.
- **Security**: Never commit `.env` files, API keys, or secrets.