"""November MCP server. Tools, one resource, and one prompt. No weather call."""
from http import server

from mcp.server.fastmcp import FastMCP

REFUND_POLICY = "If you are not satisfied with your purchase, you can return it within 30 days for a full refund."

def add(a: int, b: int) -> int:
    """Return the sum of a and b."""
    return a + b

def shipping_cost(country: str) -> str:
    """Return The shipping cost to {country} is 100 USD."""
    return f"The shipping cost to {country} is 100 USD."


def favorite_food(country: str) -> str:
    """Return The favorite food of {country} is Pizza."""
    return f"The favorite food of {country} is Pizza."


def refund_policy() -> str:
    """Return REFUND_POLICY unchanged."""
    return REFUND_POLICY


def ask_about_topic(topic: str) -> str:
    """Return Can you please explain the concept of '{topic}'?"""
    return f"Can you please explain the concept of '{topic}'?"


def build_mcp_server() -> FastMCP:
    """FastMCP named Demo.

    Tool add(a, b) returns the sum.
    Tool get_shipping_cost(country) uses shipping_cost.
    Tool get_favorite_food(country) uses favorite_food.
    Resource resource://refund_policy uses refund_policy.
    Prompt name ask_about_topic. Its text comes from ask_about_topic.
    """
    server = FastMCP(name="Demo")
    server.add_tool(add, name="add")
    server.add_tool(shipping_cost, name="get_shipping_cost")
    server.add_tool(favorite_food, name="get_favorite_food")
    server.resource("resource://refund_policy")(refund_policy)
    server.prompt(name="ask_about_topic")(ask_about_topic)
    return server

if __name__ == "__main__":
    server = build_mcp_server()
    server.run()