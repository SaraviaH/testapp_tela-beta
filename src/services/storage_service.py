"""
Local JSON File Storage Service for Tela Boutique
"""
import os
import json
from typing import Dict, Any, List, Optional
from src.models.product import Product
from src.models.cart_item import CartItem
from src.models.order import Order
from src.models.user import User
from src.data.mock_data import INITIAL_PRODUCTS, DEMO_USER

STORAGE_FILE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "storage_data.json"))

class StorageService:
    def __init__(self):
        self._ensure_storage_exists()

    def _ensure_storage_exists(self):
        if not os.path.exists(STORAGE_FILE):
            initial_data = {
                "current_user": DEMO_USER.to_dict(),
                "users": {
                    DEMO_USER.email: {
                        "email": DEMO_USER.email,
                        "password": "123456",  # Demo password
                        "profile": DEMO_USER.to_dict()
                    }
                },
                "cart": [
                    {
                        "product": INITIAL_PRODUCTS[0].to_dict(), # Algodón Premium Blanco
                        "meters": 2
                    },
                    {
                        "product": INITIAL_PRODUCTS[4].to_dict(), # Lino Natural Beige
                        "meters": 1
                    }
                ],
                "favorites": ["prod-1", "prod-5", "prod-8"],
                "orders": [
                    {
                        "order_number": "#TB-2024-0001",
                        "date_str": "15 mayo 2026",
                        "items": [
                            {"product": INITIAL_PRODUCTS[0].to_dict(), "meters": 2},
                            {"product": INITIAL_PRODUCTS[4].to_dict(), "meters": 1},
                            {"product": INITIAL_PRODUCTS[9].to_dict(), "meters": 1}
                        ],
                        "subtotal": 93.00,
                        "shipping_cost": 8.00,
                        "total": 101.00,
                        "customer_name": "Juan Díaz",
                        "customer_phone": "987 654 321",
                        "delivery_address": "Av. Las Flores 450, Miraflores, Lima",
                        "payment_method": "Transferencia bancaria",
                        "status": "Confirmado"
                    },
                    {
                        "order_number": "#TB-2024-0002",
                        "date_str": "10 mayo 2026",
                        "items": [
                            {"product": INITIAL_PRODUCTS[1].to_dict(), "meters": 2},
                            {"product": INITIAL_PRODUCTS[5].to_dict(), "meters": 2}
                        ],
                        "subtotal": 87.50,
                        "shipping_cost": 8.00,
                        "total": 95.50,
                        "customer_name": "Juan Díaz",
                        "customer_phone": "987 654 321",
                        "delivery_address": "Av. Las Flores 450, Miraflores, Lima",
                        "payment_method": "Yape",
                        "status": "Enviado"
                    },
                    {
                        "order_number": "#TB-2024-0003",
                        "date_str": "05 mayo 2026",
                        "items": [
                            {"product": INITIAL_PRODUCTS[7].to_dict(), "meters": 3},
                            {"product": INITIAL_PRODUCTS[10].to_dict(), "meters": 1}
                        ],
                        "subtotal": 131.00,
                        "shipping_cost": 8.00,
                        "total": 139.00,
                        "customer_name": "Juan Díaz",
                        "customer_phone": "987 654 321",
                        "delivery_address": "Av. Las Flores 450, Miraflores, Lima",
                        "payment_method": "Plin",
                        "status": "Entregado"
                    }
                ]
            }
            self._save_all(initial_data)

    def _load_all(self) -> Dict[str, Any]:
        try:
            with open(STORAGE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading storage: {e}")
            return {}

    def _save_all(self, data: Dict[str, Any]):
        try:
            with open(STORAGE_FILE, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving storage: {e}")

    # User Auth
    def get_current_user(self) -> Optional[User]:
        data = self._load_all()
        user_dict = data.get("current_user")
        if user_dict:
            return User.from_dict(user_dict)
        return None

    def set_current_user(self, user: Optional[User]):
        data = self._load_all()
        data["current_user"] = user.to_dict() if user else None
        self._save_all(data)

    def register_user(self, email: str, password: str, name: str) -> User:
        data = self._load_all()
        users = data.get("users", {})
        if email in users:
            raise ValueError("El correo electrónico ya está registrado.")
        
        initials = "".join([p[0].upper() for p in name.split()[:2]]) or "UB"
        new_user = User(email=email, name=name, avatar_initials=initials)
        users[email] = {
            "email": email,
            "password": password,
            "profile": new_user.to_dict()
        }
        data["users"] = users
        data["current_user"] = new_user.to_dict()
        self._save_all(data)
        return new_user

    def authenticate_user(self, email: str, password: str) -> Optional[User]:
        data = self._load_all()
        users = data.get("users", {})
        if email in users and users[email].get("password") == password:
            user = User.from_dict(users[email]["profile"])
            data["current_user"] = user.to_dict()
            self._save_all(data)
            return user
        return None

    # Cart Operations
    def get_cart(self) -> List[CartItem]:
        data = self._load_all()
        cart_list = data.get("cart", [])
        return [CartItem.from_dict(item) for item in cart_list]

    def save_cart(self, cart_items: List[CartItem]):
        data = self._load_all()
        data["cart"] = [item.to_dict() for item in cart_items]
        self._save_all(data)

    # Favorites Operations
    def get_favorites(self) -> List[str]:
        data = self._load_all()
        return data.get("favorites", [])

    def save_favorites(self, fav_ids: List[str]):
        data = self._load_all()
        data["favorites"] = fav_ids
        self._save_all(data)

    # Orders Operations
    def get_orders(self) -> List[Order]:
        data = self._load_all()
        orders_list = data.get("orders", [])
        return [Order.from_dict(o) for o in orders_list]

    def add_order(self, order: Order):
        data = self._load_all()
        orders_list = data.get("orders", [])
        orders_list.insert(0, order.to_dict())  # Add new orders at the top
        data["orders"] = orders_list
        # Clear cart on order creation
        data["cart"] = []
        self._save_all(data)

# Singleton instance
storage = StorageService()
