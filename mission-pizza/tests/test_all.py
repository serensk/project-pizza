import pytest
import asyncio
import sys
import os

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

from src.backend import PizzaBackend
from src.pizza_mcp_server import list_menu, place_order
from src.agents.ordering_agent import OrderingAgent
from src.agents.scheduling_agent import SchedulingAgent

@pytest.mark.asyncio
async def test_backend_menu():
    menu = await PizzaBackend.list_menu()
    assert len(menu) > 0
    assert menu[0]['name'] == 'Margherita'

@pytest.mark.asyncio
async def test_backend_order():
    order = await PizzaBackend.place_order("Pepperoni", "large", "Tester")
    assert order['pizza_name'] == "Pepperoni"
    assert order['size'] == "large"
    assert order['status'] == "baking"

@pytest.mark.asyncio
async def test_mcp_tool_list_menu():
    # Test the generated tool wrapper
    result = await list_menu()
    assert isinstance(result, list)
    assert len(result) == 4

@pytest.mark.asyncio
async def test_ordering_agent_intent():
    agent = OrderingAgent()
    # Test Intent: Menu
    res_menu = await agent.run("Show me the menu")
    assert res_menu['action'] == "list_menu"
    
    # Test Intent: Order
    res_order = await agent.run("I want a small Hawaiian")
    assert res_order['action'] == "place_order"
    assert res_order['data']['pizza_name'] == "Hawaiian"
    assert res_order['data']['size'] == "small"

@pytest.mark.asyncio
async def test_scheduling_agent_flow():
    scheduler = SchedulingAgent()
    order_data = {"order_id": "test_123"}
    res = await scheduler.coordinate_delivery(order_data)
    assert res['booking']['status'] == "confirmed"
    assert "test_123" in res['booking']['title']
