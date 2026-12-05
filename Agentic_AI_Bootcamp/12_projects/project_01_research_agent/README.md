# Project 01: Multi-Agent Research Assistant

An autonomous multi-agent research intelligence system built with **LangGraph**, **Pydantic**, and **Streamlit**.

---

## 🏗️ Architecture & Control Flow

```
[START]
   │
   ▼
[Researcher Agent] ─── (Conducts multi-source data discovery)
   │
   ▼
[Analyst Agent] ────── (Evaluates citations, extracts trends & risks)
   │
   ▼
[Formatter Agent] ──── (Compiles executive briefing in Markdown)
   │
   ▼
[END]
```

---

## 🚀 How to Run

1. Navigate to the project directory:
   ```bash
   cd 12_projects/project_01_research_agent
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Launch the Streamlit web application:
   ```bash
   streamlit run app.py
   ```

4. Open your browser at `http://localhost:8501`, enter a research topic, and click **Launch Research Workflow**.
