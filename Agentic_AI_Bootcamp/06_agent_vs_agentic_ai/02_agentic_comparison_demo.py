"""
Demonstration: Traditional Linear AI Chain vs. Autonomous Agentic AI Workflow
============================================================================
This script clearly demonstrates the difference between:
1. Traditional Non-Agentic Chain: Static single-pass invocation without error correction.
2. Agentic AI State Machine: Iterative planning, tool execution, output verification, and self-correction.
"""

from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, START, END

# --- 1. Traditional Non-Agentic Flow (Single Pass) ---
def non_agentic_pipeline(prompt: str) -> str:
    print("\n--- Running Traditional Non-Agentic Chain ---")
    print(f"1. Prompt received: '{prompt}'")
    # Single-pass execution (fails if draft contains bugs or missing dependencies)
    draft = "def calculate_average(nums): return sum(nums) / len(nums) # (Fails on empty list!)"
    print(f"2. Raw Output: {draft}")
    return draft

# --- 2. Agentic AI Workflow (Iterative State Machine with Reflection) ---
class AgenticState(TypedDict):
    task: str
    code_draft: str
    test_result: str
    is_verified: bool
    iteration: int

def coder_node(state: AgenticState) -> Dict[str, Any]:
    iteration = state.get("iteration", 0) + 1
    if iteration == 1:
        # Initial attempt
        code = "def calculate_average(nums):\n    return sum(nums) / len(nums)"
    else:
        # Corrected attempt based on verifier feedback
        code = "def calculate_average(nums: list) -> float:\n    \"\"\"Calculates average with zero-division guard.\"\"\"\n    if not nums:\n        return 0.0\n    return sum(nums) / len(nums)"
        
    print(f"  [Coder Agent (Iter {iteration})]: Generated code implementation.")
    return {"code_draft": code, "iteration": iteration}

def verifier_node(state: AgenticState) -> Dict[str, Any]:
    code = state["code_draft"]
    # Verify edge cases (e.g. empty list)
    if "if not nums" in code or "len(nums) == 0" in code:
        print("  [Verifier Agent]: Validated code - Edge cases and type guards passed!")
        return {"test_result": "PASSED", "is_verified": True}
    else:
        print("  [Verifier Agent]: FAILED! Code raises ZeroDivisionError when nums=[] is passed. Requesting fix.")
        return {"test_result": "FAILED", "is_verified": False}

def decide_next_step(state: AgenticState):
    if state["is_verified"] or state["iteration"] >= 3:
        return "__end__"
    return "coder"

# Build Agentic StateGraph
builder = StateGraph(AgenticState)
builder.add_node("coder", coder_node)
builder.add_node("verifier", verifier_node)

builder.add_edge(START, "coder")
builder.add_edge("coder", "verifier")
builder.add_conditional_edges("verifier", decide_next_step, {"coder": "coder", "__end__": END})

agentic_workflow = builder.compile()

if __name__ == "__main__":
    prompt = "Write a robust function to compute the average of a numbers list."
    
    # 1. Run Traditional Chain
    non_agentic_pipeline(prompt)
    
    # 2. Run Agentic AI Workflow
    print("\n--- Running Autonomous Agentic AI Workflow ---")
    initial_state = {
        "task": prompt,
        "code_draft": "",
        "test_result": "",
        "is_verified": False,
        "iteration": 0
    }
    result = agentic_workflow.invoke(initial_state)
    print("\n[Final Verified Agentic Output]:")
    print(result["code_draft"])
