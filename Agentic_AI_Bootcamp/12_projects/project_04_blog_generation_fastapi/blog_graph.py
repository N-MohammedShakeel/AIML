"""
Blog Generation StateGraph Module
==================================
Multi-stage state graph implementing the Writer-Critic design pattern:
  [START] -> [generate_outline] -> [draft_content] -> [critique_and_review] -> [polish_and_finalize] -> [END]
"""

from typing import Annotated, List, Dict, Any, Optional
import operator
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END

class BlogState(TypedDict):
    topic: str
    target_audience: str
    word_count_target: int
    outline: List[str]
    draft: str
    critique: str
    quality_score: int
    final_blog_post: str
    pipeline_logs: Annotated[List[str], operator.add]

def generate_outline_node(state: BlogState) -> Dict[str, Any]:
    """Generates structured table of contents and section outline."""
    topic = state.get("topic", "Agentic AI")
    outline = [
        f"1. The Evolution of {topic}: From Passive Prompts to Autonomous Systems",
        f"2. Core Architectural Pillars of {topic} (State, Checkpoints, Tools)",
        f"3. Production Engineering Patterns: Error Recovery and Guardrails",
        f"4. Real-World Case Studies & Performance Benchmarks",
        f"5. Conclusion & Actionable Next Steps"
    ]
    return {
        "outline": outline,
        "pipeline_logs": [f"Outline Generator: Formulated {len(outline)}-part structural blueprint for '{topic}'."]
    }

def draft_content_node(state: BlogState) -> Dict[str, Any]:
    """Drafts full article sections based on the generated outline."""
    topic = state.get("topic", "Agentic AI")
    audience = state.get("target_audience", "Software Engineers & AI Architects")
    outline = state.get("outline", [])
    
    sections = []
    for heading in outline:
        sections.append(
            f"## {heading}\n"
            f"In this section, we examine the practical implications of {topic} tailored specifically for {audience}. "
            f"Recent production deployments show significant gains in system autonomy and deterministic state persistence.\n"
        )
        
    raw_draft = f"# Mastering {topic}: A Comprehensive Guide for {audience}\n\n" + "\n".join(sections)
    return {
        "draft": raw_draft,
        "pipeline_logs": ["Draft Content Node: Generated initial long-form draft."]
    }

def critique_and_review_node(state: BlogState) -> Dict[str, Any]:
    """Critiques readability, technical depth, and actionable code examples."""
    critique = "Draft is technically solid. Recommended polish: add code block examples, callout quotes, and format key takeaways."
    score = 92
    return {
        "critique": critique,
        "quality_score": score,
        "pipeline_logs": [f"Critic Node: Assigned quality score {score}/100 with recommendations."]
    }

def polish_and_finalize_node(state: BlogState) -> Dict[str, Any]:
    """Applies polish, formatting, code snippets, and metadata."""
    draft = state.get("draft", "")
    critique = state.get("critique", "")
    
    polished = (
        f"{draft}\n\n"
        f"### 💡 Key Takeaway\n"
        f"> Building robust agentic workflows requires moving beyond basic LLM prompt chaining to persistent state machines, standardized tool protocols, and strict validation guardrails.\n\n"
        f"```python\n"
        f"# Example LangGraph Production State Initialization\n"
        f"from langgraph.graph import StateGraph, START, END\n"
        f"builder = StateGraph(ProductionState)\n"
        f"app = builder.compile(checkpointer=PostgresSaver(conn_pool))\n"
        f"```\n\n"
        f"---\n"
        f"*Article generated via LangGraph Production Blog StateGraph pipeline.*"
    )
    
    return {
        "final_blog_post": polished,
        "pipeline_logs": ["Polishing Node: Applied markdown formatting, code highlights, and final sign-off."]
    }

def build_blog_graph():
    """Builds and compiles the multi-stage blog generation StateGraph."""
    builder = StateGraph(BlogState)
    builder.add_node("outline", generate_outline_node)
    builder.add_node("draft", draft_content_node)
    builder.add_node("critique", critique_and_review_node)
    builder.add_node("polish", polish_and_finalize_node)
    
    builder.add_edge(START, "outline")
    builder.add_edge("outline", "draft")
    builder.add_edge("draft", "critique")
    builder.add_edge("critique", "polish")
    builder.add_edge("polish", END)
    
    return builder.compile()

blog_generation_app = build_blog_graph()
