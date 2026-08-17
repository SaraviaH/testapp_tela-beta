"""
Product Data Model
"""
from dataclasses import dataclass, asdict
from typing import Dict, Any

@dataclass
class Product:
    id: str
    name: str
    category: str
    quality: str
    color: str
    color_hex: str
    price_per_meter: float
    stock: int
    width: str
    description: str
    image_path: str
    is_available: bool = True
    is_featured: bool = False
    is_new: bool = False
    sales_count: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Product":
        return cls(**data)
