"""
User Data Model
"""
from dataclasses import dataclass, asdict
from typing import Dict, Any, List

@dataclass
class User:
    email: str
    name: str
    phone: str = ""
    address: str = ""
    avatar_initials: str = "JD"
    favorites: List[str] = None

    def __post_init__(self):
        if self.favorites is None:
            self.favorites = []

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "User":
        return cls(**data)
