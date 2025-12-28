
from mcp.server.fastmcp import FastMCP
from src.backend import PizzaBackend
import asyncio

# Initialize FastMCP Server
mcp = FastMCP("MissionPizza")


@mcp.tool()
async def list_menu() -> dict:
    """
    List all available pizzas
    """
    # Auto-generated implementation
    # Maps to Backend method: list_menu
    try:
        if hasattr(PizzaBackend, "list_menu"):
            method = getattr(PizzaBackend, "list_menu")
            # Call with keyword arguments
            result = await method()
            return result
        else:
            return {"error": "Method not implemented in backend"}
    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
async def place_order(pizza_name: str, size: str, customer_name: str = 'Anonymous') -> dict:
    """
    Place a new pizza order
    """
    # Auto-generated implementation
    # Maps to Backend method: place_order
    try:
        if hasattr(PizzaBackend, "place_order"):
            method = getattr(PizzaBackend, "place_order")
            # Call with keyword arguments
            result = await method(pizza_name=pizza_name, size=size, customer_name=customer_name)
            return result
        else:
            return {"error": "Method not implemented in backend"}
    except Exception as e:
        return {"error": str(e)}


@mcp.tool()
async def get_order_status(order_id: str) -> dict:
    """
    Get the status of a specific order
    """
    # Auto-generated implementation
    # Maps to Backend method: get_order_status
    try:
        if hasattr(PizzaBackend, "get_order_status"):
            method = getattr(PizzaBackend, "get_order_status")
            # Call with keyword arguments
            result = await method(order_id=order_id)
            return result
        else:
            return {"error": "Method not implemented in backend"}
    except Exception as e:
        return {"error": str(e)}


def main():
    print("Starting Mission Pizza MCP Server...")
    mcp.run()

if __name__ == "__main__":
    main()
