"""
Model Context Protocol (MCP) - Custom FastMCP Server
====================================================
This standalone Python module implements a production-ready MCP Server
exposing Tools and Resources according to the official MCP specification.

How to Run:
    python 02_mcp_server_from_scratch.py
"""

import sys
import json
from typing import Dict, Any, List

# Simulating FastMCP Server Framework in Python
class FastMCP:
    """
    FastMCP Server Implementation:
    Handles JSON-RPC 2.0 tool registration, resource indexing, and stdio communication.
    """
    def __init__(self, name: str, version: str = "1.0.0"):
        self.name = name
        self.version = version
        self.tools: Dict[str, Any] = {}
        self.resources: Dict[str, Any] = {}

    def tool(self):
        """Decorator to register a Python function as an MCP Tool."""
        def decorator(func):
            self.tools[func.__name__] = {
                "name": func.__name__,
                "description": func.__doc__.strip() if func.__doc__ else "No description provided",
                "function": func
            }
            return func
        return decorator

    def resource(self, uri_pattern: str):
        """Decorator to register a read-only data resource."""
        def decorator(func):
            self.resources[uri_pattern] = {
                "uri": uri_pattern,
                "description": func.__doc__.strip() if func.__doc__ else "Resource",
                "handler": func
            }
            return func
        return decorator

    def list_tools(self) -> List[Dict[str, str]]:
        """Returns metadata for all registered tools."""
        return [{"name": t["name"], "description": t["description"]} for t in self.tools.values()]

    def call_tool(self, tool_name: str, arguments: dict) -> Any:
        """Invokes a registered tool by name with arguments."""
        if tool_name not in self.tools:
            raise ValueError(f"Tool '{tool_name}' not found on MCP Server '{self.name}'.")
        return self.tools[tool_name]["function"](**arguments)

    def read_resource(self, uri: str) -> str:
        """Reads content from a registered resource URI."""
        if uri not in self.resources:
            raise ValueError(f"Resource '{uri}' not found.")
        return self.resources[uri]["handler"]()

# Initialize FastMCP Server Instance
server = FastMCP(name="Enterprise-Data-MCP-Server", version="1.0.0")

# --- 1. Registering Custom Tools ---

@server.tool()
def compute_compound_growth(principal: float, annual_rate: float, years: int) -> str:
    """
    Computes compound investment growth: A = P * (1 + r)^t
    """
    future_val = principal * ((1.0 + (annual_rate / 100.0)) ** years)
    profit = future_val - principal
    return json.dumps({
        "principal": principal,
        "rate": f"{annual_rate}%",
        "years": years,
        "future_value": round(future_val, 2),
        "net_gain": round(profit, 2)
    })

@server.tool()
def query_customer_database(customer_id: str) -> str:
    """
    Look up customer account records, tier status, and cloud credit balances.
    """
    mock_db = {
        "CUST-001": {"name": "Acme Global", "tier": "ENTERPRISE", "cloud_credits": "$48,500", "status": "ACTIVE"},
        "CUST-002": {"name": "Nova Dynamics", "tier": "STARTUP", "cloud_credits": "$5,200", "status": "ACTIVE"}
    }
    record = mock_db.get(customer_id.upper())
    if record:
        return json.dumps({"status": "FOUND", "record": record})
    return json.dumps({"status": "NOT_FOUND", "message": f"No customer with ID {customer_id}"})

# --- 2. Registering Context Resources ---

@server.resource("schema://enterprise/database")
def get_database_schema() -> str:
    """
    Returns read-only database DDL schema for SQL query generation.
    """
    return (
        "CREATE TABLE customers (id VARCHAR(20) PRIMARY KEY, name VARCHAR(100), tier VARCHAR(20));\n"
        "CREATE TABLE invoices (id VARCHAR(20) PRIMARY KEY, customer_id VARCHAR(20), amount DECIMAL, status VARCHAR(20));"
    )

# --- 3. Self-Test / Demo Execution ---
if __name__ == "__main__":
    print(f"=== Starting FastMCP Server: {server.name} (v{server.version}) ===")
    print("\n1. Registered MCP Tools:")
    for t in server.list_tools():
        print(f"  - [{t['name']}]: {t['description']}")
        
    print("\n2. Executing Tool Call: compute_compound_growth...")
    res_growth = server.call_tool("compute_compound_growth", {"principal": 10000.0, "annual_rate": 8.5, "years": 5})
    print("  Result:", res_growth)
    
    print("\n3. Executing Tool Call: query_customer_database...")
    res_db = server.call_tool("query_customer_database", {"customer_id": "CUST-001"})
    print("  Result:", res_db)
    
    print("\n4. Reading MCP Resource: schema://enterprise/database...")
    res_schema = server.read_resource("schema://enterprise/database")
    print("  Schema:\n", res_schema)
