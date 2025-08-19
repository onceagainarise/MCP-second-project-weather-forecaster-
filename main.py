import asyncio
from server.weather import mcp

async def main():
    print("Starting Weather MCP Server...")
    print("Available tools:")
    print("- get_alerts: Get weather alerts for a US state")
    print("- echo_resource: Echo a message as a resource")
    print("\nServer is running...")
    
    # Start the MCP server
    await mcp.run()

if __name__ == "__main__":
    asyncio.run(main())
