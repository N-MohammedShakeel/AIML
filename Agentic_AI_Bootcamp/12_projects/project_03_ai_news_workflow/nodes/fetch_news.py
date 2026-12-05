"""
Fetch News Node (Tavily Search Client Integration)
===================================================
This node queries Tavily API / news index to retrieve the latest breaking AI news articles.
"""

from typing import Dict, List, Any
import os

def fetch_news_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Fetches curated AI news articles based on state['query'].
    """
    query = state.get("query", "Agentic AI and LLMs")
    
    # In production with API key:
    # from tavily import TavilyClient
    # client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    # response = client.search(query=query, topic="news", max_results=5)
    
    simulated_articles = [
        {
            "title": "DeepSeek and Anthropic Unveil New State Machine Agent Frameworks",
            "source": "Tech AI Dispatch",
            "url": "https://example.com/news/agent-frameworks-2026",
            "content": "New industry benchmarks reveal multi-agent state machines outperform single-agent chains by 38% in complex software engineering workflows."
        },
        {
            "title": "OpenAI Introduces Advanced Reasoning API with Built-in Checkpointing",
            "source": "VentureBeat AI",
            "url": "https://example.com/news/openai-checkpointing",
            "content": "Developers can now pause, review, and fork long-running reasoning sessions via native persistent checkpointer endpoints."
        },
        {
            "title": "Model Context Protocol Surpasses 10 Million Active Tool Connections",
            "source": "Developer Ecosystem Weekly",
            "url": "https://example.com/news/mcp-adoption",
            "content": "Anthropic's open MCP standard has been integrated into major IDEs, cloud providers, and enterprise knowledge repositories."
        }
    ]
    
    return {
        "articles": simulated_articles,
        "step_log": [f"Fetch News Node: Retrieved {len(simulated_articles)} articles for query '{query}'."]
    }
