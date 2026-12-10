"""In-memory store of users, tokens and orders."""
from dataclasses import dataclass, field


@dataclass
class User:
    id: int
    name: str
    is_admin: bool = False


@dataclass
class Order:
    id: int
    customer_id: int
    total_cents: int
    status: str = "open"


@dataclass
class Store:
    users: dict = field(default_factory=dict)
    tokens: dict = field(default_factory=dict)
    orders: dict = field(default_factory=dict)
