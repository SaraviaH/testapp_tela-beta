"""
Cart Item Model
"""
from dataclasses import dataclass, asdict
from typing import Dict, Any
from src.models.product import Product

@dataclass
class CartItem:
    product: Product
    meters: int

    @property
    def subtotal(self) -> float:
        return self.product.price_per_meter * self.meters

    def to_dict(self) -> Dict[str, Any]:
        return {
            "product": self.product.to_dict(),
            "meters": self.meters
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "CartItem":
        return cls(
            product=Product.from_dict(data["product"]),
            meters=data["meters"]
        )
