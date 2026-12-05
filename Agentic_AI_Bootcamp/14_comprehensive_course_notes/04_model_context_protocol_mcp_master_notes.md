# Model Context Protocol (MCP) - Master Technical Notes

---

## 1. The MCP Paradigm

**Model Context Protocol (MCP)** is an open industry standard that simplifies how AI assistants connect to enterprise data repositories, business tools, and internal APIs.

```
┌─────────────────────────────────────────────────────────────┐
│                       MCP HOST                              │
│       (Claude Desktop, Cursor IDE, LangGraph Agents)        │
└──────────────┬───────────────────────────────┬──────────────┘
               │ stdio Transport               │ SSE / HTTP Transport
               ▼                               ▼
┌──────────────────────────────┐ ┌────────────────────────────┐
│      LOCAL MCP SERVER        │ │      REMOTE MCP SERVER     │
│   (Local Files, Git, DB)     │ │   (Cloud SaaS, Analytics)  │
└──────────────────────────────┘ └────────────────────────────┘
```

---

## 2. Protocol Primitives

Every MCP Server communicates via **JSON-RPC 2.0** and can expose three fundamental primitives:

### 1. Tools (`tools/list`, `tools/call`)
Dynamic functions that LLMs can invoke to perform operations (e.g. executing SQL, calculating metrics, triggering webhooks).

### 2. Resources (`resources/list`, `resources/read`)
Read-only contextual data documents identified by custom URI schemes (`file://`, `postgres://`, `docs://`).

### 3. Prompts (`prompts/list`, `prompts/get`)
Standardized, parameterized prompt templates stored and maintained on the MCP Server.

---

## 3. FastMCP Python Server Pattern

```python
from mcp.server.fastmcp import FastMCP

# Initialize Server
mcp = FastMCP("Analytics-Engine")

# Expose Tool
@mcp.tool()
def compute_churn_rate(active_start: int, churned: int) -> float:
    """Computes customer churn rate percentage."""
    if active_start <= 0:
        return 0.0
    return (churned / active_start) * 100.0

# Expose Resource
@mcp.resource("config://company/metrics")
def get_metrics_definition() -> str:
    """Returns documentation of company KPI definitions."""
    return "Churn is defined as subscription cancellations within a 30-day window."

if __name__ == "__main__":
    mcp.run()
```

---

## 4. Host Integration Matrix

| Feature | Claude Desktop | Cursor IDE | Custom LangGraph Agent |
| :--- | :--- | :--- | :--- |
| **Config Location** | `claude_desktop_config.json` | Settings -> Features -> MCP | Direct Python adapter / client |
| **Default Transport** | `stdio` | `stdio` / `command` | `stdio` or `SSE` |
| **Registry Support** | Smithery AI (`npx -y @smithery/cli`) | Manual or Smithery | Programmatic dynamic discovery |
