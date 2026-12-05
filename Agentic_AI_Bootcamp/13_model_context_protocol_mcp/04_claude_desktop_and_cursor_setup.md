# Configuring MCP with Claude Desktop, Cursor IDE & Smithery AI

## 1. Claude Desktop Configuration

Claude Desktop acts as an **MCP Host** that connects to local or remote MCP servers via `stdio` transport.

### Configuration File Location
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

### Sample `claude_desktop_config.json`
```json
{
  "mcpServers": {
    "enterprise-data-server": {
      "command": "python",
      "args": [
        "c:/AIML/Agentic_AI_Bootcamp/13_model_context_protocol_mcp/02_mcp_server_from_scratch.py"
      ],
      "env": {
        "ENV": "production"
      }
    },
    "postgres-mcp": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-postgres",
        "postgresql://postgres:password@localhost:5432/mydb"
      ]
    },
    "filesystem-mcp": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "c:/AIML/Agentic_AI_Bootcamp"
      ]
    }
  }
}
```

---

## 2. Cursor IDE MCP Integration

Cursor IDE supports native Model Context Protocol tools within the Composer and Chat interfaces.

### Setup Steps in Cursor
1. Open **Cursor Settings** (`Ctrl + ,` or `Cmd + ,`).
2. Navigate to **Features** -> **MCP Servers**.
3. Click **Add New MCP Server**:
   - **Name**: `Local-Python-MCP`
   - **Type**: `command`
   - **Command**: `python c:/AIML/Agentic_AI_Bootcamp/13_model_context_protocol_mcp/02_mcp_server_from_scratch.py`
4. Toggle server **Enabled**. Cursor will automatically index all exposed tools and display a green connection status.

---

## 3. Smithery AI Registry (`smithery.ai`)

**Smithery AI** is the global public registry and package manager for Model Context Protocol servers.

### Installing MCP Servers with Smithery CLI
1. **Search for Servers**:
   ```bash
   npx -y @smithery/cli search postgres
   ```
2. **Install to Claude Desktop**:
   ```bash
   npx -y @smithery/cli install @smithery/server-github --client claude
   ```
3. **Install to Cursor IDE**:
   ```bash
   npx -y @smithery/cli install @smithery/server-brave-search --client cursor
   ```
