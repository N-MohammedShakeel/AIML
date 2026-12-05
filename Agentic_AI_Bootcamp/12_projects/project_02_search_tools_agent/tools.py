"""
Tool Suite for Intelligent Search & Execution Agent
===================================================
Contains custom tool implementations annotated with @tool:
1. web_search_tool: Retrieves real-time web knowledge.
2. arxiv_search_tool: Retrieves academic research preprints.
3. python_repl_tool: Evaluates safe mathematical and computational expressions.
4. system_metrics_tool: Retrieves simulated infrastructure metrics.
"""

from langchain_core.tools import tool
import json

@tool
def web_search_tool(query: str) -> str:
    """
    Search the public web for real-time information, news, documentation, or domain facts.
    """
    # Simulated search engine lookup
    simulated_index = {
        "langgraph 2026": "LangGraph version 0.2+ introduces unified functional APIs, enhanced checkpointing with Postgres and SQLite, and tight LangGraph Studio debugging integrations.",
        "mcp anthropic": "Model Context Protocol (MCP) open-sourced by Anthropic provides a universal client-server architecture for AI tool integration.",
        "nvidia gpu h100": "NVIDIA H100 Tensor Core GPUs provide up to 4x faster training and 30x faster inference for transformer models."
    }
    
    q_lower = query.lower()
    for key, val in simulated_index.items():
        if any(word in q_lower for word in key.split()):
            return f"[Web Search Result]: {val}"
            
    return f"[Web Search Result]: Found relevant industry articles on '{query}'. High relevance to modern AI engineering practices."

@tool
def arxiv_search_tool(topic: str) -> str:
    """
    Search scientific preprints on arXiv for academic papers, methodologies, and benchmarks.
    """
    return f"[arXiv Preprint]: 'Emergent Autonomous Behaviors in Multi-Agent Systems' (arXiv:2501.04821v2) - Focuses on {topic}."

@tool
def python_repl_tool(code_expression: str) -> str:
    """
    Safely evaluate arithmetic and math expressions (e.g. '1024 * 768 / 1000' or '2 ** 16').
    """
    try:
        allowed = "0123456789+-*/().% "
        if not all(c in allowed for c in code_expression):
            return "Error: Expression contains prohibited characters. Only basic arithmetic operators are allowed."
        result = eval(code_expression, {"__builtins__": {}}, {})
        return f"Calculated Result: {result}"
    except Exception as e:
        return f"REPL Execution Error: {str(e)}"

@tool
def system_metrics_tool(server_id: str) -> str:
    """
    Fetch simulated CPU, GPU, and RAM telemetry for a given server ID.
    """
    metrics = {
        "cluster-gpu-01": {"gpu_util": "87%", "vram_used": "72GB / 80GB", "temperature": "64C", "status": "OPTIMAL"},
        "cluster-api-01": {"cpu_util": "42%", "ram_used": "18GB / 64GB", "load_avg": "1.24", "status": "HEALTHY"}
    }
    data = metrics.get(server_id.lower(), {"status": "UNKNOWN_SERVER_ID"})
    return json.dumps(data, indent=2)

ALL_TOOLS = [web_search_tool, arxiv_search_tool, python_repl_tool, system_metrics_tool]
