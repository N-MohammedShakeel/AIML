"""
LangChain & LangGraph Client for Model Context Protocol (MCP)
=============================================================
This module demonstrates how to connect LangChain and LangGraph agent pipelines
to external MCP Servers, automatically translating MCP Tool definitions into
LangChain StructuredTools and binding them to the LLM agent state machine.
"""

from typing import List, Dict, Any, Annotated, Sequence
from typing_extensions import TypedDict
from langchain_core.tools import StructuredTool
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition

# Import the server we defined in 02_mcp_server_from_scratch
from importlib import import_module
import sys
import os

# Dynamic import helper
sys.path.append(os.path.dirname(__file__))
mcp_module = import_module("02_mcp_server_from_scratch")
mcp_server = mcp_module.server

def convert_mcp_to_langchain_tools(server_instance) -> List[StructuredTool]:
    """
    Adapter function: Iterates over registered tools on the FastMCP Server
    and converts them into LangChain-compatible StructuredTool objects.
    """
    lc_tools = []
    for tool_name, tool_data in server_instance.tools.items():
        func = tool_data["function"]
        description = tool_data["description"]
        
        lc_tool = StructuredTool.from_function(
            func=func,
            name=tool_name,
            description=description
        )
        lc_tools.append(lc_tool)
        
    return lc_tools

# State Schema
class MCPAgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]

def mcp_agent_node(state: MCPAgentState) -> Dict[str, Any]:
    """
    Agent Node: Evaluates prompt and emits tool_calls targetting MCP tools.
    """
    messages = state["messages"]
    last_msg = messages[-1]
    
    if isinstance(last_msg, ToolMessage):
        return {
            "messages": [AIMessage(content=f"MCP Tool Execution Result Processed:\n{last_msg.content}")]
        }
        
    text = last_msg.content.lower()
    if "compound" in text or "growth" in text:
        tool_call = {
            "name": "compute_compound_growth",
            "args": {"principal": 50000.0, "annual_rate": 12.0, "years": 10},
            "id": "mcp_call_001"
        }
        return {"messages": [AIMessage(content="", tool_calls=[tool_call])]}
    elif "customer" in text or "cust" in text:
        tool_call = {
            "name": "query_customer_database",
            "args": {"customer_id": "CUST-001"},
            "id": "mcp_call_002"
        }
        return {"messages": [AIMessage(content="", tool_calls=[tool_call])]}
    else:
        return {"messages": [AIMessage(content="I am an MCP-connected Agent. I can query customer databases and calculate compound growth via FastMCP.")]}

def build_mcp_agent():
    """Builds and compiles the MCP-connected LangGraph agent."""
    tools = convert_mcp_to_langchain_tools(mcp_server)
    
    builder = StateGraph(MCPAgentState)
    builder.add_node("agent", mcp_agent_node)
    builder.add_node("tools", ToolNode(tools))
    
    builder.add_edge(START, "agent")
    builder.add_conditional_edges("agent", tools_condition)
    builder.add_edge("tools", "agent")
    
    return builder.compile()

if __name__ == "__main__":
    print("=== Testing LangGraph Client with FastMCP Server ===")
    app = build_mcp_agent()
    
    print("\n--- Test 1: Customer Database Lookup via MCP ---")
    res1 = app.invoke({"messages": [HumanMessage(content="Query customer profile for CUST-001")]})
    for m in res1["messages"]:
        print(f"[{m.__class__.__name__}]: {m.content if m.content else m.tool_calls}")
        
    print("\n--- Test 2: Financial Calculation via MCP ---")
    res2 = app.invoke({"messages": [HumanMessage(content="Calculate compound growth for $50k at 12% over 10 years")]})
    for m in res2["messages"]:
        print(f"[{m.__class__.__name__}]: {m.content if m.content else m.tool_calls}")
