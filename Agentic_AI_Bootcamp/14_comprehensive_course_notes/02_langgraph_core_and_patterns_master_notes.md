# LangGraph Core Architecture & Agentic Design Patterns - Master Technical Notes

---

## 1. Why LangGraph? (Beyond Linear DAGs)

Traditional orchestration engines (Airflow, LangChain Chains) operate on **Directed Acyclic Graphs (DAGs)**. DAGs only execute in one forward direction:

$$A \longrightarrow B \longrightarrow C \longrightarrow \text{END}$$

However, real-world Agentic AI requires **Cycles, Feedback Loops, and Stateful Branching**:

$$\text{Plan} \longrightarrow \text{Execute Tool} \longrightarrow \text{Observe Output} \longrightarrow \text{Critique/Reflect} \longrightarrow \text{Re-Plan / Loop}$$

**LangGraph** models agent workflows as generalized cyclic state machines where state evolves deterministically across nodes and edges.

---

## 2. Fundamental LangGraph Building Blocks

```
┌─────────────────────────────────────────────────────────────┐
│                      StateGraph(Schema)                     │
│                                                             │
│   [START] ────────► (Node A: Python Function)               │
│                            │                                │
│                            ▼                                │
│                   [Conditional Edge]                        │
│                   /                \                        │
│                  ▼                  ▼                       │
│           (Node B: Tool)       (Node C: Evaluator)          │
│                  │                  │                       │
│                  └───────► ◄────────┘                       │
│                            │                                │
│                            ▼                                │
│                          [END]                              │
└─────────────────────────────────────────────────────────────┘
```

### 2.1 State Schema & Reducers
The **State** is a shared dictionary, dataclass, or Pydantic model passed to every node.
- **Overwrite (Default)**: New key values overwrite prior values.
- **Reducers (`Annotated[Type, reducer_func]`)**: Controls how updates are merged.
  - `operator.add`: Appends elements to lists.
  - `add_messages`: Merges message histories, updating messages matching identical IDs and appending new ones.

```python
from typing import Annotated, List
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], add_messages]
    iteration_counter: int
```

---

### 2.2 Nodes
Nodes are standard Python functions (sync or async) that take `state` as input and return a dictionary of state updates:

```python
def my_node(state: AgentState) -> dict:
    return {"iteration_counter": state["iteration_counter"] + 1}
```

---

### 2.3 Edges & Conditional Routing
- **Normal Edge (`add_edge(node_a, node_b)`)**: Deterministic transition from `node_a` to `node_b`.
- **Conditional Edge (`add_conditional_edges(source, routing_func, path_map)`)**: Dynamically evaluates the state and routes to the next node name.

---

### 2.4 ToolNode & `tools_condition`
LangGraph's prebuilt `ToolNode` automatically executes all `tool_calls` present in the last `AIMessage` and returns corresponding `ToolMessage` instances:

```python
from langgraph.prebuilt import ToolNode, tools_condition

builder.add_node("tools", ToolNode([search_tool, math_tool]))
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")
```

---

## 3. The Six Essential Agentic Design Patterns

### Pattern 1: Prompt Chaining
Decomposes complex problems into a linear sequence of specialized prompts where each step acts as a quality gate before the next.
- *Use Case*: Article writing (Outline -> Draft -> Edit), Document extraction.

### Pattern 2: Parallelization (Fan-Out / Fan-In)
Executes multiple independent LLM calls concurrently to reduce total latency and aggregate multi-dimensional perspectives.
- *Use Case*: Multi-perspective sentiment and risk analysis, concurrent translations.

### Pattern 3: Routing
Classifies input intent and directs execution to dedicated domain expert nodes with specialized prompts and tools.
- *Use Case*: Customer support triage (Technical vs Billing vs General).

### Pattern 4: Orchestrator-Worker (Dynamic Subtask Decomposition)
A central Orchestrator LLM breaks a large goal into $N$ dynamic subtasks and uses LangGraph's `Send()` API to dispatch workers in parallel before synthesizing the final output.
- *Use Case*: Multi-module code generation, deep research across multiple sub-topics.

### Pattern 5: Evaluator-Optimizer (Generator-Critic Loop)
One LLM generates candidate solutions, while an Evaluator LLM critiques the draft and produces structured feedback. If the score falls below a threshold, the feedback is fed back in a loop.
- *Use Case*: Code generation with self-debugging, contract drafting.

### Pattern 6: Human-in-the-Loop (HITL)
Pauses graph execution before high-risk mutations (financial transfers, database updates, emails) via `interrupt_before` or `interrupt_after`. Humans review state, edit values, and resume execution.
- *Use Case*: Wire transfers, production server actions, compliance sign-offs.

---

## 4. State Persistence & Streaming Modes

### Checkpointing
- **`MemorySaver`**: Ephemeral in-memory checkpointing for local testing.
- **`SqliteSaver` / `PostgresSaver`**: Database-backed checkpointing supporting multi-thread conversation isolation (`thread_id`), state rollbacks, and time-travel debugging.

### Streaming Modes
- `stream_mode="updates"`: Yields deltas emitted by each completed node.
- `stream_mode="values"`: Yields the full state snapshot after each node.
- `stream_mode="messages"`: Streams token-by-token LLM output.
- `astream_events(version="v2")`: Streams internal event lifecycles (`on_chain_start`, `on_tool_start`, `on_tool_end`).
