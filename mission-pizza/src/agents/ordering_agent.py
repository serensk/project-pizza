from src.pizza_mcp_server import list_menu, place_order, get_order_status
from src.agents.utils import SimulatedLLM
import asyncio

class OrderingAgent:
    def __init__(self):
        self.llm = SimulatedLLM(system_prompt="You are a helpful Pizza Order Assistant.")
        self.available_tools = ["list_menu", "place_order", "get_order_status"]

    async def run(self, user_input: str):
        print(f"[{self.__class__.__name__}] received: {user_input}")
        
        # 1. Think (LLM)
        decision = await self.llm.generate_tool_call(user_input, self.available_tools)
        
        if not decision:
            return {"response": "I didn't understand the order. Try asking for the menu.", "data": None}
        
        # 2. Act (Tool Call)
        print(f"[{self.__class__.__name__}] calling tool: {decision['tool']}")
        tool_name = decision['tool']
        args = decision['args']
        
        result = None
        if tool_name == "list_menu":
            result = await list_menu()
        elif tool_name == "place_order":
            result = await place_order(**args)
        elif tool_name == "get_order_status":
             # Mock ID usage
            result = await get_order_status(args.get('order_id', 'unknown'))

        # 3. Respond
        natural_response = await self.llm.generate_response(user_input, result)
        
        return {
            "response": natural_response,
            "data": result, # Raw data to pass to next agent
            "action": tool_name
        }
