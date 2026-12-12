# Writers' Orchard

A calm, nature-themed educational writing platform built to counter information overload and strengthen research and writing skills. Learners choose a topic, explore **real, pre-existing external web resources** curated by the Librarian Agent, write an essay in their own voice, and receive structured AI feedback on both **conceptual comprehension** and **writing quality**.

> **Core Domain Rule:** Library resources are always real, pre-existing external web sources retrieved and filtered by the Librarian Agent—never AI-generated study articles or fabricated URLs.

---

## Phased Roadmap

| Phase | Target | Focus & Scope |
| :--- | :--- | :--- |
| **Phase 0: NLP Course MVP** *(Active)* | College NLP Deliverable | Topic selection, Librarian Agent (Tavily web retrieval + Gemini filtering), persistent SQLite Library per topic, Evaluator Agent (comprehension + writing feedback), and a minimal web UI. |
| **Phase 1: CS50x MVP** | Web Application | FastAPI backend expansion, Supabase (Auth + Postgres), interactive Garden UI, rich writing desk, and post-writing assessment. |
| **Phase 2: AI Engineering Portfolio** | Advanced AI Systems | Live debounced AI mentoring (SSE), RAG over saved Library resources, automated LLM evals, `pytest` suite, observability/tracing, Docker, and CI/CD. |
| **Phase 3: Production & Scale** | Public Launch | Caching, rate limiting, community writing archive, analytics, and charity-driven sustainability flows. |

See [docs/phase0-spec.md](docs/phase0-spec.md) for the active Phase 0 scope and [docs/vision.md](docs/vision.md) for the full architectural roadmap.

---

## Local Setup (Git Bash on Windows)

1. **Create a virtual environment** (if `.venv` does not already exist):
   ```bash
   python -m venv .venv
   ```

2. **Activate `.venv` in Git Bash**:
   ```bash
   source .venv/Scripts/activate
   ```

3. **Install Phase 0 dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**:
   ```bash
   cp .env.example .env
   ```
   Fill in your `GEMINI_API_KEY` and `TAVILY_API_KEY` in `.env` (never commit `.env`).

5. **Run the FastAPI backend**:
   ```bash
   uvicorn backend.main:app --reload
   ```
   Health check: `http://127.0.0.1:8000/health` | API docs: `http://127.0.0.1:8000/docs`

6. **Run tests**:
   ```bash
   pytest
   ```
