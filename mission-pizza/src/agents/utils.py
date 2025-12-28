import re
import asyncio
import json

class SimulatedLLM:
    """
    Simulates an LLM by matching user prompts to predefined 'intents' 
    and selecting the appropriate tool call.
    """
    def __init__(self, system_prompt: str):
        self.system_prompt = system_prompt

    async def generate_tool_call(self, message: str, available_tools: list) -> dict:
        """
        Returns a dict: {"tool": "name", "args": {}} or None.
        """
        msg_lower = message.lower()
        
        # Ordering Agent Logic
        if "menu" in msg_lower and "list_menu" in str(available_tools):
            return {"tool": "list_menu", "args": {}}
        
        if ("order" in msg_lower or "want" in msg_lower) and "place_order" in str(available_tools):
            # Extract pizza name - Simplistic extraction
            pizza_name = "Margherita" # default
            if "pepperoni" in msg_lower: pizza_name = "Pepperoni"
            if "hawaiian" in msg_lower: pizza_name = "Hawaiian"
            
            size = "medium"
            if "large" in msg_lower: size = "large"
            if "small" in msg_lower: size = "small"

            return {
                "tool": "place_order",
                "args": {"pizza_name": pizza_name, "size": size, "customer_name": "User"}
            }
        
        if "status" in msg_lower and "get_order_status" in str(available_tools):
            # Try to find something that looks like an ID? 
            # In this mocked flow, we might need context. 
            # For now, just return None or mock.
            pass

        # Scheduling Agent Logic
        if "schedule" in msg_lower or "availability" in msg_lower:
             if "check_availability" in str(available_tools):
                 return {"tool": "check_availability", "args": {"date": "2025-01-01"}} # Mock date
        
        if "book" in msg_lower and "book_slot" in str(available_tools):
            return {"tool": "book_slot", "args": {"date": "2025-01-01", "time": "19:00", "title": "Pizza Delivery"}}

        return None

    async def generate_response(self, message: str, tool_result: dict = None) -> str:
        """
        Generates a natural language response based on tool result.
        """
        if not tool_result:
            return "I'm not sure how to help with that."
        
        result = tool_result
        if isinstance(result, list): # Menu list
            names = [p['name'] for p in result]
            return f"Here is the menu: {', '.join(names)}"
        
        if "order_id" in result:
            return f"Order placed! ID: {result['order_id']}. Estimated time: {result['estimated_delivery_time']}"
        
        if "status" in result and result["status"] == "confirmed":
            return f"Delivery scheduled for {result['time']} on {result['date']}."
            
        return f"Done: {str(result)}"
