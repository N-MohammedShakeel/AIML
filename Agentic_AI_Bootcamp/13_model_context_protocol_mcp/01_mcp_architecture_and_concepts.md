# Model Context Protocol (MCP) - Architecture, Components & Design Standards

## 1. What is the Model Context Protocol (MCP)?

**Model Context Protocol (MCP)** is an open protocol initiated by Anthropic that standardizes how Artificial Intelligence applications (LLM Clients & IDEs) connect to external tools, databases, APIs, and file systems.

### The Fragmented Ecosystem Problem
Before MCP, every AI developer had to write custom tool wrappers and integrations for each LLM framework:
- LangChain Tools had one interface.
- OpenAI Function Calling had a different JSON schema format.
- Claude Desktop required proprietary plugins.
- Cursor IDE / VS Code had separate plugin mechanisms.

Whenever a tool (e.g., PostgreSQL query tool or GitHub PR inspector) changed, all wrappers broke.

```
[Before MCP: M x N Fragmentation]
   OpenAI Assistant   ─────── Custom DB Connector ─────── PostgreSQL
   Claude Desktop     ─────── Custom Slack Plugin ─────── Slack
   Cursor IDE         ─────── Custom GitHub Script ────── GitHub

[With MCP: Standardized Architecture]
   OpenAI / Claude / Cursor / LangGraph (MCP Hosts / Clients)
                              │  JSON-RPC 2.0 Protocol
                              ▼
           MCP Standardized Protocol Layer (stdio / SSE)
                              ▲
                              │
   MCP PostgreSQL Server | MCP GitHub Server | MCP File Server
```

---

## 2. Core Architectural Roles in MCP

MCP defines three distinct roles:

```
┌─────────────────────────────────────────────────────────────┐
│                      MCP HOST                               │
│  (e.g., Claude Desktop, Cursor IDE, LangGraph Application)   │
│                                                             │
│   ┌─────────────────────────────────────────────────────┐   │
│   │                    MCP CLIENT                       │   │
│   │  (Manages 1-to-1 connection lifecycle to a Server)  │   │
│   └──────────────────────────┬──────────────────────────┘   │
└──────────────────────────────┼──────────────────────────────┘
                               │ JSON-RPC 2.0 (stdio or SSE)
                               ▼
┌─────────────────────────────────────────────────────────────┐
│                      MCP SERVER                             │
│  (Exposes Resources, Prompts, and Tools to the Client)      │
└─────────────────────────────────────────────────────────────┘
```

1. **MCP Host**: The front-end or orchestrator application (e.g., Claude Desktop, Cursor IDE, or custom LangGraph agent). The Host coordinates multiple MCP clients.
2. **MCP Client**: An internal protocol entity inside the Host that maintains an active bidirectional connection (1-to-1) with a specific MCP Server.
3. **MCP Server**: A lightweight program that provides structured capabilities (tools, data resources, and pre-built prompts) via the MCP specification.

---

## 3. The Three Core Primitives of MCP

Every MCP server can expose one or more of these three capabilities:

### 1. Tools (`tools/list`, `tools/call`)
Executable functions that allow LLMs to take actions in external systems (e.g., `execute_sql_query`, `send_slack_message`, `calculate_portfolio_risk`).
- Tools take structured JSON arguments.
- Returns text, images, or JSON data.

### 2. Resources (`resources/list`, `resources/read`)
Data files, database schemas, documentation, or application logs that provide read-only context to the LLM (similar to GET endpoints in REST).
- Identified by unique URIs (e.g., `postgres://db/schema` or `file:///logs/access.log`).

### 3. Prompts (`prompts/list`, `prompts/get`)
Pre-engineered prompt templates and multi-step workflows stored on the server side to ensure domain consistency.

---

## 4. MCP Communication Transports

MCP operates over standard **JSON-RPC 2.0** message envelopes across two supported transport layers:

1. **Standard I/O (`stdio`) Transport**:
   - The MCP Host spawns the MCP Server as a local child sub-process.
   - Messages are exchanged over standard input (`stdin`) and standard output (`stdout`).
   - Fastest, most secure for local machine workflows (used by Claude Desktop and Cursor IDE).

2. **Server-Sent Events (`SSE`) / HTTP Transport**:
   - The MCP Server runs as an independent network daemon over HTTP.
   - Ideal for remote cloud servers, microservices, and multi-tenant enterprise deployments.
