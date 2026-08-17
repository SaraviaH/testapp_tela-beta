"""
Category Data Model
"""
from dataclasses import dataclass

@dataclass
class Category:
    id: str
    name: str
    image_path: str
    item_count: int = 0
