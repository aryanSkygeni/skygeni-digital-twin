from mcp_server.rep_performance_tools import mcp

if __name__ == "__main__":
    print("🚀 Starting Sales Insights MCP Server on http://127.0.0.1:8080/mcp")
    mcp.run(transport="streamable-http", host="127.0.0.1", port=8080)