"""
AI News StateGraph Builder
===========================
Defines the state schema and compiles the linear news processing pipeline:
  [START] -> [fetch_news] -> [summarize_news] -> [save_results] -> [END]
"""

from typing import Annotated, List, Dict, Any
import operator
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

from nodes.fetch_news import fetch_news_node
from nodes.summarize_news import summarize_news_node
from nodes.save_results import save_results_node

class AINewsState(TypedDict):
    """Schema tracking the AI News intelligence generation state."""
    query: str
    articles: List[Dict[str, Any]]
    summary_digest: str
    saved_filepath: str
    step_log: Annotated[List[str], operator.add]

def build_ai_news_graph():
    """Builds and compiles the AI News StateGraph."""
    builder = StateGraph(AINewsState)
    
    builder.add_node("fetch_news", fetch_news_node)
    builder.add_node("summarize_news", summarize_news_node)
    builder.add_node("save_results", save_results_node)
    
    builder.add_edge(START, "fetch_news")
    builder.add_edge("fetch_news", "summarize_news")
    builder.add_edge("summarize_news", "save_results")
    builder.add_edge("save_results", END)
    
    return builder.compile()

ai_news_pipeline = build_ai_news_graph()
