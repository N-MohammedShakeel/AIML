"""
Streamlit Web Dashboard: AI News StateGraph Intelligence
========================================================
Run with:
    streamlit run app.py
"""

import streamlit as st
import os
from graph_builder import build_ai_news_graph

st.set_page_config(page_title="AI News Intelligence Workflow", page_icon="📰", layout="wide")

st.title("📰 AI News StateGraph Intelligence Workflow")
st.markdown("Autonomous multi-node news ingestion, executive synthesis, and persistent export using LangGraph StateGraph.")

col1, col2 = st.columns([3, 1])
with col1:
    search_query = st.text_input("Enter AI Domain / Topic:", value="Agentic AI and LLM Frameworks")
with col2:
    st.write("")
    st.write("")
    launch_btn = st.button("🚀 Fetch & Synthesize", type="primary")

if launch_btn and search_query.strip():
    app = build_ai_news_graph()
    
    with st.spinner("Executing StateGraph nodes (Fetch -> Summarize -> Export)..."):
        initial_state = {
            "query": search_query.strip(),
            "articles": [],
            "summary_digest": "",
            "saved_filepath": "",
            "step_log": []
        }
        
        result = app.invoke(initial_state)
        
        st.subheader("⚡ Node Execution Telemetry")
        for log in result["step_log"]:
            st.success(f"✅ {log}")
            
        st.divider()
        st.subheader("📋 Executive Intelligence Digest")
        st.markdown(result["summary_digest"])
        
        if result["saved_filepath"] and os.path.exists(result["saved_filepath"]):
            with open(result["saved_filepath"], "r", encoding="utf-8") as f:
                content = f.read()
            st.download_button(
                label="📥 Download Markdown Digest",
                data=content,
                file_name=os.path.basename(result["saved_filepath"]),
                mime="text/markdown"
            )
