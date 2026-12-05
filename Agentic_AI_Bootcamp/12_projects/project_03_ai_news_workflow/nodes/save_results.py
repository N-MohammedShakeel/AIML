"""
Save Results Node
=================
Persists the final summarized news intelligence digest into Markdown and JSON files on disk.
"""

from typing import Dict, Any
import json
import os
from datetime import datetime

def save_results_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Saves the digest output to local files.
    """
    digest = state.get("summary_digest", "")
    query = state.get("query", "ai_news")
    articles = state.get("articles", [])
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_query = "".join(c for c in query if c.isalnum() or c in (' ', '_')).rstrip().replace(' ', '_').lower()
    
    output_dir = os.path.join(os.path.dirname(__file__), "..", "output")
    os.makedirs(output_dir, exist_ok=True)
    
    md_filename = os.path.join(output_dir, f"news_digest_{safe_query}_{timestamp}.md")
    json_filename = os.path.join(output_dir, f"news_digest_{safe_query}_{timestamp}.json")
    
    # Save Markdown
    with open(md_filename, "w", encoding="utf-8") as f:
        f.write(digest)
        
    # Save JSON
    with open(json_filename, "w", encoding="utf-8") as f:
        json.dump({"query": query, "timestamp": timestamp, "articles": articles, "digest": digest}, f, indent=2)
        
    log_msg = f"Save Results Node: Exported digest to '{os.path.basename(md_filename)}' and JSON archive."
    
    return {
        "saved_filepath": md_filename,
        "step_log": [log_msg]
    }
