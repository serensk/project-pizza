import asyncio
import sys
# Ensure src is in path
import os
sys.path.append(os.getcwd())

from src.agents.ordering_agent import OrderingAgent
from src.agents.scheduling_agent import SchedulingAgent

async def main():
    print("=========================================")
    print("Mission Pizza AI System Initialized")
    print("=========================================\n")

    ordering_agent = OrderingAgent()
    scheduling_agent = SchedulingAgent()

    # User Input Simulation
    user_inputs = [
        "What's on the menu?",
        "I'd like to order a large Pepperoni pizza."
    ]

    for user_input in user_inputs:
        print(f"\nUser: \"{user_input}\"")
        print("-" * 40)
        
        # 1. Ordering Agent
        result = await ordering_agent.run(user_input)
        print(f"Ordering Agent: \"{result['response']}\"")
        
        # 2. Handoff to Scheduling (if order placed)
        if result.get("action") == "place_order" and result.get("data"):
            print("\n>> Triggering Agent Handoff: Ordering -> Scheduling")
            print("-" * 40)
            schedule_result = await scheduling_agent.coordinate_delivery(result["data"])
            print(f"Scheduling Agent: \"{schedule_result['response']}\"")
            print(f"System: Final Confirmation - {schedule_result['booking']}")
    
    print("\n=========================================")
    print("Mission Complete: Pizza AI-Ready!")
    print("=========================================")

if __name__ == "__main__":
    asyncio.run(main())
