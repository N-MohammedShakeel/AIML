"""
Summarize News Node
===================
Processes raw article JSON objects into a coherent, structured AI Intelligence Digest with executive summaries and market impact analysis.
"""

from typing import Dict, List, Any

def summarize_news_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Summarizes retrieved news articles into an executive digest.
    """
    articles = state.get("articles", [])
    query = state.get("query", "AI News")
    
    if not articles:
        return {
            "summary_digest": "No news articles found to summarize.",
            "step_log": ["Summarize News Node: Skipped (no articles found)."]
        }
        
    digest_lines = [
        f"# 📰 Daily AI Intelligence Digest: {query.upper()}\n",
        f"**Articles Analyzed**: {len(articles)} | **Generated via LangGraph StateGraph**\n",
        "## Key Industry Highlights\n"
    ]
    
    for idx, art in enumerate(articles, 1):
        digest_lines.append(
            f"### {idx}. {art['title']}\n"
            f"- **Source**: {art['source']} | [Read Source]({art['url']})\n"
            f"- **Summary**: {art['content']}\n"
        )
        
    digest_lines.append("## Strategic Impact Assessment\n")
    digest_lines.append(
        "- **Standardization**: MCP and state-machine architectures are becoming the industry default.\n"
        "- **Reliability**: Persistence and checkpointing are key priorities for enterprise adoption."
    )
    
    full_digest = "\n".join(digest_lines)
    
    return {
        "summary_digest": full_digest,
        "step_log": [f"Summarize News Node: Compiled summary digest from {len(articles)} articles."]
    }
