
from mcp.server.mcpserver import MCPServer

# Create MCP server
mcp = MCPServer("Weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get the weather for a given location."""

    return f"It's cool in {location}!"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
