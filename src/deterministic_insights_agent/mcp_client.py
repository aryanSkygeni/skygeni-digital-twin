from fastmcp.client import Client, StreamableHttpTransport

async def call_tool(tool_name: str, data: dict) -> dict:
    async with Client(
        name="Deterministic MCP Client",
        transport=StreamableHttpTransport(url="http://127.0.0.1:8080/mcp")
    ) as mcp_client:
        # print(f"Calling tool '{tool_name}' with data: {data}")
        response = await mcp_client.call_tool(tool_name, {"payload": data})
        # print(f"Received response: {response}")
        return response
