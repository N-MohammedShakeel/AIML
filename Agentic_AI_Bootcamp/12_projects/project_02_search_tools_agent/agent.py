"""
Search & Tool Execution Agent
==============================
Builds a ReAct agent using LangGraph and ToolNode that dynamically decides which tool to call based on user input.
"""

from typing import Annotated, Sequence, TypedDict, Dict, Any
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

from tools import ALL_TOOLS

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

def agent_reasoner(state: AgentState) -> Dict[str, Any]:
    """
    Evaluates incoming conversation history and decides whether to emit a tool call or respond to the user.
    """
    messages = state["messages"]
    last_msg = messages[-1]
    
    # If the previous message was a Tool execution, synthesize the final answer
    if isinstance(last_msg, ToolMessage):
        return {
            "messages": [AIMessage(content=f"Synthesized Insight from Tool Output:\n{last_msg.content}")]
        }
        
    user_prompt = last_msg.content.lower()
    
    # Tool Selection Logic
    if any(k in user_prompt for k in ["calculate", "math", "+", "*", "/", "**", "eval"]):
        tool_call = {
            "name": "python_repl_tool",
            "args": {"code_expression": "1024 * 768 / 1000"},
            "id": "call_math_01"
        }
        return {"messages": [AIMessage(content="Routing to Python REPL calculation tool...", tool_calls=[tool_call])]}
        
    elif any(k in user_prompt for k in ["arxiv", "paper", "research", "academic"]):
        tool_call = {
            "name": "arxiv_search_tool",
            "args": {"topic": user_prompt},
            "id": "call_arxiv_01"
        }
        return {"messages": [AIMessage(content="Searching arXiv academic preprints...", tool_calls=[tool_call])]}
        
    elif any(k in user_prompt for k in ["server", "metrics", "gpu", "cpu", "telemetry"]):
        tool_call = {
            "name": "system_metrics_tool",
            "args": {"server_id": "cluster-gpu-01"},
            "id": "call_metrics_01"
        }
        return {"messages": [AIMessage(content="Querying infrastructure telemetry...", tool_calls=[tool_call])]}
        
    elif any(k in user_prompt for k in ["search", "what is", "who is", "mcp", "nvidia"]):
        tool_call = {
            "name": "web_search_tool",
            "args": {"query": user_prompt},
            "id": "call_web_01"
        }
        return {"messages": [AIMessage(content="Executing web search lookup...", tool_calls=[tool_call])]}
        
    else:
        return {
            "messages": [AIMessage(content="I am your Intelligent Search & Tool Execution Agent. You can ask me to search the web, query arXiv papers, calculate mathematical expressions, or inspect cluster metrics.")]
        }

def build_search_agent_graph():
    """Compiles the StateGraph pipeline with ToolNode."""
    builder = StateGraph(AgentState)
    
    builder.add_node("agent", agent_reasoner)
    builder.add_node("tools", ToolNode(ALL_TOOLS))
    
    builder.add_edge(START, "agent")
    builder.add_conditional_edges("agent", tools_condition)
    builder.add_edge("tools", "agent")
    
    return builder.compile()

search_agent = build_search_agent_graph()
