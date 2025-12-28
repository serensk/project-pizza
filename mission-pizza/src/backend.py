import asyncio
import uuid
from datetime import datetime, timedelta
from typing import List, Dict, Optional

# Mock Data
MENU_DB = [
    {"id": "p1", "name": "Margherita", "price": 12.0, "ingredients": ["tomato", "mozzarella", "basil"]},
    {"id": "p2", "name": "Pepperoni", "price": 14.0, "ingredients": ["tomato", "mozzarella", "pepperoni"]},
    {"id": "p3", "name": "Hawaiian", "price": 15.0, "ingredients": ["tomato", "mozzarella", "ham", "pineapple"]},
    {"id": "p4", "name": "Veggie Supreme", "price": 16.0, "ingredients": ["tomato", "mozzarella", "peppers", "onions", "mushrooms"]}
]

ORDERS_DB: Dict[str, Dict] = {}

class PizzaBackend:
    @staticmethod
    async def list_menu() -> List[Dict]:
        """Returns the full menu."""
        # Simulate db latency
        await asyncio.sleep(0.1)
        return MENU_DB

    @staticmethod
    async def place_order(pizza_name: str, size: str, customer_name: str = "Anonymous") -> Dict:
        """Places an order and returns the order details."""
        await asyncio.sleep(0.5) # Simulate processing
        
        # Find pizza price
        pizza = next((p for p in MENU_DB if p["name"].lower() == pizza_name.lower()), None)
        base_price = pizza["price"] if pizza else 10.0
        
        # Size multiplier
        multiplier = {"small": 0.8, "medium": 1.0, "large": 1.2}.get(size.lower(), 1.0)
        final_price = round(base_price * multiplier, 2)

        order_id = str(uuid.uuid4())[:8]
        est_time = datetime.now() + timedelta(minutes=30)
        
        order = {
            "order_id": order_id,
            "customer_name": customer_name,
            "pizza_name": pizza_name,
            "size": size,
            "status": "baking",
            "total_price": final_price,
            "estimated_delivery_time": est_time.isoformat()
        }
        
        ORDERS_DB[order_id] = order
        print(f"[Backend] New order placed: {order_id} for {customer_name}")
        return order

    @staticmethod
    async def get_order(order_id: str) -> Optional[Dict]:
        """Retrieves an order by ID."""
        await asyncio.sleep(0.1)
        return ORDERS_DB.get(order_id)
