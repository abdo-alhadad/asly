"""One file per part of the shop; store/urls.py imports the views from here."""

from .cart import cart_add, cart_detail, cart_remove, cart_update
from .catalog import product_detail, shop
from .checkout import checkout, order_success
from .home import home
from .pages import about
from .system import healthz, serve_media
from .tracking import track

__all__ = [
    "home",
    "shop",
    "product_detail",
    "cart_detail",
    "cart_add",
    "cart_update",
    "cart_remove",
    "checkout",
    "order_success",
    "track",
    "about",
    "serve_media",
    "healthz",
]
