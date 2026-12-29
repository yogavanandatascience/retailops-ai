"""Explicit allowlist: read-only functions, no arbitrary SQL or refund action."""
from .db import get_order, get_tracking
from .retrieval import search

def execute(name, order_id, query, identity, mode):
    if name == "get_order":
        return get_order(order_id, identity) if order_id else None
    if name == "get_tracking":
        return get_tracking(order_id, identity) if order_id else None
    if name == "search_policy":
        return search(query, identity, mode)
    raise ValueError("Tool not permitted")
