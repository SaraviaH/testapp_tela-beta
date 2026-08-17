"""
Order Data Model
"""
from dataclasses import dataclass, field
from typing import List, Dict, Any
from src.models.cart_item import CartItem

@dataclass
class Order:
    order_number: str
    date_str: str
    items: List[CartItem]
    subtotal: float
    shipping_cost: float
    total: float
    customer_name: str
    customer_phone: str
    delivery_address: str
    payment_method: str
    status: str = "Confirmado"  # Confirmado, Enviado, Entregado, Cancelado

    def to_dict(self) -> Dict[str, Any]:
        return {
            "order_number": self.order_number,
            "date_str": self.date_str,
            "items": [item.to_dict() for item in self.items],
            "subtotal": self.subtotal,
            "shipping_cost": self.shipping_cost,
            "total": self.total,
            "customer_name": self.customer_name,
            "customer_phone": self.customer_phone,
            "delivery_address": self.delivery_address,
            "payment_method": self.payment_method,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Order":
        items = [CartItem.from_dict(item_data) for item_data in data.get("items", [])]
        return cls(
            order_number=data["order_number"],
            date_str=data["date_str"],
            items=items,
            subtotal=data["subtotal"],
            shipping_cost=data["shipping_cost"],
            total=data["total"],
            customer_name=data.get("customer_name", ""),
            customer_phone=data.get("customer_phone", ""),
            delivery_address=data.get("delivery_address", ""),
            payment_method=data.get("payment_method", ""),
            status=data.get("status", "Confirmado")
        )
