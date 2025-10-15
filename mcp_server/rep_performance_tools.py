from typing import Dict, Any
from fastmcp import FastMCP
from mcp_server.rep_performance_helpers import (
    get_top_performers,
    get_high_potential_underperformers,
    get_pipeline_burners
)

# Create the MCP server instance (but don't run here)
mcp = FastMCP("Sales Insights MCP Server")

@mcp.tool()
def top_reps_tool(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Identify top-performing sales reps based on cumulative win contribution."""
    # print("📩 Tool 'top_reps_tool' called with data:", payload["data"])
    return {"top_reps": get_top_performers(payload["data"])}

@mcp.tool()
def high_potential_tool(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Identify high-potential underperforming reps."""
    return {"high_potential": get_high_potential_underperformers(payload["data"])}

@mcp.tool()
def pipeline_burners_tool(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Identify reps pursuing large deals but with below-average win rates."""
    return {"pipeline_burners": get_pipeline_burners(payload["data"])}