"""The storefront views, one file per part of the shop.

    home.py      the home page
    catalog.py   the collection page and a single product
    cart.py      the cart
    checkout.py  checkout and the "order placed" page
    tracking.py  order tracking
    pages.py     the about page
    system.py    uploaded photos and the health check

`store/urls.py` imports the view functions from here.
"""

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
