from src.calendar_mcp_server import check_availability, book_slot
from src.agents.utils import SimulatedLLM
import asyncio

class SchedulingAgent:
    def __init__(self):
        self.llm = SimulatedLLM(system_prompt="You are a Logistics Coordinator.")
        self.available_tools = ["check_availability", "book_slot"]

    async def coordinate_delivery(self, order_data: dict) -> dict:
        """
        Receives order data and acts autonomously to schedule delivery.
        """
        print(f"[{self.__class__.__name__}] received order details: {order_data.get('order_id')}")
        
        # 1. Check availability
        print(f"[{self.__class__.__name__}] Checking availability...")
        slots = check_availability(date="2025-01-01") # Mock date logic
        
        # 2. Decide (LLM Logic simulation)
        # Select first slot
        selected_slot = slots[0] if slots else "20:00"
        
        # 3. Book
        print(f"[{self.__class__.__name__}] Booking slot {selected_slot}...")
        booking = book_slot(date="2025-01-01", time=selected_slot, title=f"Delivery for Order {order_data.get('order_id')}")
        
        return {
            "response": f"Delivery scheduled for {booking['time']}.",
            "booking": booking
        }
