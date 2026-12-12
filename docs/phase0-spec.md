# Phase 0 Specification — NLP Course MVP

> **Goal:** Deliver a lean, working MVP for the college NLP course that proves the core AI/NLP loop of Writers' Orchard without the overhead of 3D WebGL, authentication, or full production infrastructure.

## 1. Core Features (In Scope)
1. **Topic Selection:**
   - Support domain categories (plus "Other") via random roll, filtered random roll (excluding chosen categories), or manual selection.
2. **Librarian Agent (Web Retrieval & Filtering):**
   - Given a selected topic, search the web for **real, pre-existing external resources** (articles, encyclopedias, guides).
   - Filter out low-quality/irrelevant links and return a clean, structured list of 3–5 verified resources (title, URL, source snippet/extracted text).
   - *Strict Rule:* Never generate synthetic study articles or fabricated URLs.
3. **Persistent Library Storage:**
   - Store retrieved resources per topic in a lightweight database (e.g., SQLite or Supabase) with stable IDs, timestamps, and a default `user_id`.
   - Re-selecting an existing topic retrieves its saved Library section rather than re-scraping from scratch.
4. **Evaluator Agent (Essay Assessment):**
   - Accept a user's written essay alongside the topic's saved Library resources.
   - Evaluate and return structured feedback on:
     - **Conceptual Comprehension:** How accurately the essay reflects and synthesizes the retrieved sources.
     - **Writing Quality:** Clarity, structure, grammar, and style alignment.
5. **Minimal UI:**
   - A clean, lightweight web interface to pick a topic, browse the Library section, write/submit an essay, and view evaluation feedback.
   - *(Optional — build only after backend works):* A simple static 2D Garden view with clickable hotspots for The Library and The Writing Desk.

## 2. Out of Scope for Phase 0
- 3D Garden / Three.js / WebGL rendering
- User authentication / login flows ("The Gate")
- Live keystroke-by-keystroke AI mentoring (SSE streaming)
- Rich text editor extras (sticky notes, highlighters, inline image search)
- Library volunteering, community sharing, and in-game cosmetics economy
- Docker, CI/CD, and cloud deployment

## 3. Course Requirements & Grading Notes
- *(Add your professor's specific rubric, required NLP techniques, or demo deadline here.)*