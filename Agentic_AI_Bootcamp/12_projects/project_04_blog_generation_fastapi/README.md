# Project 04: Production Blog Generation & Multi-Language Translation API

A production-grade REST API built with **FastAPI** and **LangGraph** orchestrating a multi-stage Writer-Critic blog generation pipeline and a localized translation graph.

---

## 🏗️ StateGraph Architecture

### 1. Blog Generator Graph (`blog_graph.py`)
```
[START]
   │
   ▼
[generate_outline] ─── (Structures section blueprints)
   │
   ▼
[draft_content] ────── (Generates technical long-form content)
   │
   ▼
[critique_and_review]  (Evaluates readability and assigns quality score)
   │
   ▼
[polish_and_finalize] ─ (Applies formatting, callout quotes, code snippets)
   │
   ▼
[END]
```

### 2. Translation Graph (`translation_graph.py`)
```
[START] ──► [translate_text] ──► [localize_and_refine] ──► [END]
```

---

## 🚀 How to Run

### 1. Install Dependencies & Launch FastAPI Backend
```bash
cd 12_projects/project_04_blog_generation_fastapi
pip install -r requirements.txt
python main.py
```
- Interactive Swagger UI: `http://localhost:8000/docs`
- Redoc UI: `http://localhost:8000/redoc`

### 2. LangGraph Studio Visualization
```bash
langgraph dev
```

### 3. Postman API Testing
Import `postman_collection.json` into Postman to execute pre-configured integration requests.
