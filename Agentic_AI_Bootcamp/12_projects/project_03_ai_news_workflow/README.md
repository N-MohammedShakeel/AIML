# Project 03: AI News StateGraph Intelligence Workflow

An automated news discovery and intelligence synthesis pipeline implemented as a modular **LangGraph StateGraph**.

---

## 🏗️ Pipeline Architecture

```
[START]
   │
   ▼
[fetch_news] ──── (Queries news sources & returns curated articles)
   │
   ▼
[summarize_news] ─ (Generates executive intelligence digest & impact metrics)
   │
   ▼
[save_results] ─── (Exports formatted Markdown and JSON to disk)
   │
   ▼
[END]
```

---

## 🚀 How to Run

### Option 1: Streamlit Web Application
```bash
cd 12_projects/project_03_ai_news_workflow
pip install -r requirements.txt
streamlit run app.py
```

### Option 2: Headless CLI Pipeline
```bash
python run_pipeline.py --query "Autonomous AI Agents"
```
