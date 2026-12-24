"""The database tables, split by subject so each file stays short.

    catalog.py  Category · Product   what the shop sells
    orders.py   Order · OrderItem    what a customer asked for

Django finds the models through this file, so `from store.models import Product`
keeps working from anywhere in the project.
"""

from .catalog import Category, Product
from .orders import Order, OrderItem

__all__ = ["Category", "Product", "Order", "OrderItem"]
