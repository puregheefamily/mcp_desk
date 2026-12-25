import asyncio
from src.mcp_desk import build_mcp_server

def main() -> None:
    mcp = build_mcp_server()
    added = asyncio.run(mcp.call_tool("add", {"a": 3, "b": 5}))
    shipping = asyncio.run(mcp.call_tool("get_shipping_cost", {"country": "India"}))
    print("=== MCP DESK REPORT ===")
    print(f"Server: {mcp.name}")
    print(f"Add: {added}")
    print(f"Shipping: {shipping}")

if __name__ == "__main__":
    main()
