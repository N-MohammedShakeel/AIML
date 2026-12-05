"""
Streamlit Web Application: Multi-Agent Research Assistant
=========================================================
Run this application via:
    streamlit run app.py
"""

import streamlit as st
import time
from graph import create_research_graph

st.set_page_config(
    page_title="Multi-Agent Research Assistant",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Autonomous Multi-Agent Research Assistant")
st.markdown("""
This system uses a **LangGraph Multi-Agent Architecture** where specialized agents collaborate sequentially:
1. **Researcher Agent**: Conducts literature and data discovery.
2. **Analyst Agent**: Evaluates citations and formulates strategic takeaways.
3. **Formatter Agent**: Compiles a publication-ready executive briefing.
""")

st.sidebar.header("🛠️ Research Settings")
topic_input = st.sidebar.text_input("Research Topic / Keyword", value="Model Context Protocol in Enterprise AI")
depth_option = st.sidebar.selectbox("Research Depth", ["deep", "brief"], index=0)
run_btn = st.sidebar.button("🚀 Launch Research Workflow", type="primary")

if run_btn and topic_input.strip():
    app = create_research_graph()
    
    st.subheader("⚡ Live Agent Execution Pipeline")
    progress_bar = st.progress(0)
    status_container = st.container()
    
    initial_state = {
        "topic": topic_input.strip(),
        "depth": depth_option,
        "raw_findings": [],
        "key_takeaways": [],
        "executive_summary": "",
        "status_log": [],
        "is_complete": False
    }
    
    # Stream the graph step-by-step
    current_state = initial_state
    step = 0
    total_steps = 3
    
    for event in app.stream(initial_state, stream_mode="updates"):
        step += 1
        progress_bar.progress(int((step / total_steps) * 100))
        
        for node_name, updates in event.items():
            with status_container:
                st.success(f"✅ **Node Completed**: `{node_name}`")
                if "status_log" in updates:
                    for log in updates["status_log"]:
                        st.info(f"📋 {log}")
            
            # Merge updates into current_state
            for k, v in updates.items():
                if isinstance(v, list) and k in current_state and isinstance(current_state[k], list):
                    current_state[k].extend(v)
                else:
                    current_state[k] = v
        time.sleep(0.3)
        
    st.divider()
    st.subheader("📄 Generated Executive Research Briefing")
    st.markdown(current_state.get("executive_summary", "No summary generated."))
    
    with st.expander("🔍 Inspect Full Agent State Telemetry"):
        st.json(current_state)
else:
    st.info("👈 Enter a topic in the sidebar and click **Launch Research Workflow** to begin.")
