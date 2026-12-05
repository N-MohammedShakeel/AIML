"""
Streamlit Interface: Intelligent Search & Tool Execution Agent
=============================================================
Run with:
    streamlit run app.py
"""

import streamlit as st
from langchain_core.messages import HumanMessage
from agent import build_search_agent_graph

st.set_page_config(page_title="Intelligent Tool Execution Agent", page_icon="⚡", layout="wide")

st.title("⚡ Autonomous Search & Tool Execution Agent")
st.markdown("This agent autonomously selects and executes specialized tools based on your prompt (Web Search, arXiv, Python REPL, Server Metrics).")

# Session history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Sidebar tool showcase
st.sidebar.header("🛠️ Available Agent Tools")
st.sidebar.markdown("""
- 🌐 **Web Search Tool**: Real-time web knowledge.
- 📚 **arXiv Research Tool**: Scientific preprint search.
- 🧮 **Python REPL Tool**: Safe arithmetic evaluation.
- 🖥️ **System Telemetry Tool**: Server GPU/CPU metrics.
""")

st.sidebar.divider()
st.sidebar.markdown("### Quick Examples")
if st.sidebar.button("🔍 Search MCP Protocols"):
    st.session_state.sample_query = "What is Anthropic MCP?"
if st.sidebar.button("🧮 Math Calculation"):
    st.session_state.sample_query = "Calculate 1024 * 768 / 1000"
if st.sidebar.button("🖥️ Check GPU Metrics"):
    st.session_state.sample_query = "Check GPU telemetry for cluster-gpu-01"

query = st.text_input("Enter your request:", value=st.session_state.get("sample_query", ""))

if st.button("🚀 Run Agent", type="primary") and query.strip():
    app = build_search_agent_graph()
    
    with st.spinner("Agent is reasoning and executing tools..."):
        inputs = {"messages": [HumanMessage(content=query.strip())]}
        result = app.invoke(inputs)
        
        st.subheader("📋 Execution Trace")
        for msg in result["messages"]:
            msg_type = msg.__class__.__name__
            if msg_type == "HumanMessage":
                st.chat_message("user").write(msg.content)
            elif msg_type == "AIMessage":
                if getattr(msg, "tool_calls", None):
                    with st.status(f"⚙️ Agent called tool: `{msg.tool_calls[0]['name']}`", expanded=True):
                        st.json(msg.tool_calls[0]["args"])
                else:
                    st.chat_message("assistant").write(msg.content)
            elif msg_type == "ToolMessage":
                with st.expander(f"📦 Tool Output ({msg.name})", expanded=True):
                    st.code(msg.content)
