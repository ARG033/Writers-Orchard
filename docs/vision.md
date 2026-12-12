# Writers' Orchard — Full Project Vision & Roadmap

> **Note for AI Agents:** This document describes the complete multi-phase vision for architectural alignment. Do **not** build future-phase features unless explicitly requested. Refer to `docs/phase0-spec.md` for the active build.

## 1. Problem Statement & Core Vision
As AI grows and short-form content dominates the internet, traditional research and writing skills are declining among youth, while fast-paced feeds create cognitively draining **information overload**.

**Goal:** Build a calm, interactive, nature-themed web platform where users pick a topic, explore real external web resources, write essays explaining what they learned, and receive AI feedback on both **conceptual comprehension** and **writing quality**.

## 2. Spatial Concept ("The Garden")
Instead of a standard corporate dashboard, Writers' Orchard uses a comforting, nature-themed interactive space (starting simple/2D in early phases and evolving to a lightweight 3D scene in later phases):
- **The Gate:** Entry / Login.
- **The Library:** Resource and archive hub (navigation/feel inspired by the Library of Babel "Browse" experience).
- **The Writing Desk:** Focused essay workspace.
- **Future Environmental Areas:** Patio, lake, trees, stones, and additional buildings for future features.

## 3. Core User Journey (Full Product)
1. **Topic Selection:** Domain categories + "Other", supporting:
   - Random Selection (main feature, with accept/re-roll)
   - Filtered Random Selection (exclude specific categories, e.g., Medicine or Politics)
   - Manual Selection from category list
2. **Resource Gathering ("The Library"):**
   - AI searches for, filters, and organizes **real, pre-existing web resources** (strictly AI-retrieved/filtered, never AI-generated study articles).
   - **Persistent Storage:** Re-selecting a previously chosen topic retains its resources in the original Library section.
   - Archive of the user's past essays and previously discovered resources (with community browsing planned for later).
3. **Writing & Live AI Mentoring:**
   - Users can write in any style (not strictly academic); the AI adapts to their preferred style.
   - In-editor tools (Tiptap/Quill): dictionary, highlighter, sticky notes, multi-tab resource view, and integrated image search/insertion.
   - Live debounced AI mentoring (SSE streaming) for grammar, vocabulary, and paragraph structure.
4. **Post-Writing Assessment:**
   - Evaluates both writing mechanics/style and conceptual comprehension grounded in the retrieved Library sources.

## 4. Phased Development Roadmap

| Phase | Target | Focus & Scope |
| :--- | :--- | :--- |
| **Phase 0: NLP Course MVP** *(Active)* | College NLP Deliverable | Lean core NLP features: Topic selection, Librarian Agent (real web retrieval & filtering), persistent Library storage, Evaluator Agent (essay comprehension & writing feedback), and a minimal UI (Library + optional simple 2D Garden). |
| **Phase 1: CS50x MVP** | Before Dec 31 | End-to-end web app: FastAPI backend, Supabase (Auth + persistent DB), interactive Garden UI (2D or lightweight 3D with pre-made `.glb` assets), Tiptap Writing Desk, and post-writing assessment. |
| **Phase 2: AI Engineering Portfolio** | Post-CS50x | Live debounced AI mentoring (SSE), RAG over saved Library resources, automated LLM evals, `pytest` test suite, LLM observability/tracing, Docker, and CI/CD cloud deployment. |
| **Phase 3: Production & Scale** | Charity-Driven Startup | Caching, rate limiting, community writing archive, analytics, scalable infrastructure, and social-enterprise donation/monetization flows. |

## 5. Future Horizon / Ideas Parking Lot (Phases 2–3+)
*Parked here for architectural awareness only—do not implement until scheduled.*
- **Library Volunteering (Low-Friction Activities):** Users can act as "library volunteers" for faster, bite-sized engagement—evaluating and tagging web resources for different categories, or assembling community-accessible articles by combining curated blocks from multiple sources.
- **In-Game Currency & Garden Cosmetics:** An append-only reward/economy system where users earn in-game currency by writing essays or volunteering in the Library, redeemable for cosmetic upgrades and customization items in their Garden.