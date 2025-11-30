# this file will act as our backend API
import json
import os
import uuid
from datetime import datetime
from typing import List, Dict, Optional

# Static Catalog Data
CATALOG = [
    {"id":"p_001", "name":"Developer Hoodie", "price":1200, "currency":"INR", "category":"clothing", "tags":["black","cotton","warm"]},
    {"id": "p_002", "name": "Mechanical Keyboard", "price": 4500, "currency": "INR", "category": "electronics", "tags": ["rgb", "clicky", "white"]},
    {"id": "p_003", "name": "Ceramic Coffee Mug", "price": 350, "currency": "INR", "category": "kitchen", "tags": ["matte", "black", "minimalist"]},
    {"id": "p_004", "name": "AI Handbook 2025", "price": 800, "currency": "INR", "category": "books", "tags": ["learning", "hardcover"]},
    {"id": "p_005", "name": "Noise Cancelling Headphones", "price": 15000, "currency": "INR", "category": "electronics", "tags": ["silver", "wireless"]},
] 

ORDERS_FILE = "orders.json"

class CommerceManager:
    def __init__(self):
        # ensuring order file exists
        if not os.path.exists(ORDERS_FILE):
            with open(ORDERS_FILE, 'w') as f:
                json.dump([],f)
    def _load_orders(self) -> List[Dict]:
        try:
            with open(ORDERS_FILE, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_orders(self, orders: List[Dict]):
        with open(ORDERS_FILE,'w') as f:
            json.dump(orders, f, indent = 2)

    def search_products(self, query: str = None, category: str = None, max_price: int = None) -> str:
        """ Filters the catalog & returns a natural language compatible string."""
        results = []
        for item in CATALOG:
            match = True
            if category and category.lower() not in item['category'].lower():
                match = False
            if max_price and item['price'] > max_price:
                match = False

            # Text Query Filter (searches the name and tags)
            if query:
                q_str = query.lower()
                text_content = (item['name']+ " " + " ".join(item['tags'])).lower()

                if q_str not in text_content and not category:
                    match = False
            
            if match:
                results.append(item)
        
        if not results:
            return "No products found matching those criteria."
        

        # at the end we return a structured text for the LLM to read
        return json.dumps(results)
    
    def create_order(self, product_id: str, quantity: int = 1) -> Dict:
        """ Creates an order object and saves it to JSON."""

        # find product
        product = next((p for p in CATALOG if p["id"]== product_id), None)
        if not product:
            return {"status":"error", "message":f"Product ID {product_id} not found."}
        
        # then we construct the order
        total = product['price'] * quantity
        order = {
            "order_id": str(uuid.uuid4())[:8],
            "created_at": datetime.now().isoformat(),
            "items": [
                {
                    "product_id": product_id,
                    "name": product['name'],
                    "qty": quantity,
                    "unit_price": product['price']
                }
            ],
            "total_amount": total,
            "currency": product['currency']
        }

        # 3. Save
        orders = self._load_orders()
        orders.append(order)
        self._save_orders(orders)

        return {
            "status": "success", 
            "message": f"Order confirmed! ID: {order['order_id']}. Total: {total} {product['currency']}.",
            "order_details": order
        }

    def get_last_order(self) -> str:
        orders = self._load_orders()
        if not orders:
            return "You haven't placed any orders yet."
        
        last = orders[-1]
        item_name = last['items'][0]['name']
        return f"Your last order (ID: {last['order_id']}) was for {item_name} costing {last['total_amount']} {last['currency']}."

        
        


