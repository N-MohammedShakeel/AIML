"""
Headless CLI Runner for AI News StateGraph Pipeline
===================================================
Run with:
    python run_pipeline.py --query "OpenAI and Agentic AI"
"""

import argparse
from graph_builder import build_ai_news_graph

def main():
    parser = argparse.ArgumentParser(description="Run AI News Intelligence StateGraph Pipeline")
    parser.add_argument("--query", type=str, default="Agentic AI and LLM Frameworks", help="News search topic")
    args = parser.parse_args()
    
    print(f"[*] Starting AI News Pipeline for query: '{args.query}'...")
    app = build_ai_news_graph()
    
    initial_state = {
        "query": args.query,
        "articles": [],
        "summary_digest": "",
        "saved_filepath": "",
        "step_log": []
    }
    
    result = app.invoke(initial_state)
    
    print("\n--- Pipeline Execution Logs ---")
    for log in result["step_log"]:
        print(f"  [LOG] {log}")
        
    print("\n--- Generated News Digest ---")
    print(result["summary_digest"])
    print(f"\n[+] Saved Markdown Report: {result['saved_filepath']}")

if __name__ == "__main__":
    main()
