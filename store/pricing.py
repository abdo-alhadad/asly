"""Money: subtotal, delivery, total. One place, so the cart, the checkout
page and the order record can never disagree."""
from decimal import Decimal

from django.conf import settings


def shipping_for(subtotal: Decimal) -> Decimal:
    if subtotal <= 0:
        return Decimal("0.00")
    if subtotal >= settings.STORE_FREE_SHIPPING_FROM:
        return Decimal("0.00")
    return Decimal(settings.STORE_SHIPPING_FEE)


def totals(subtotal: Decimal) -> dict:
    shipping = shipping_for(subtotal)
    return {
        "subtotal": subtotal,
        "shipping": shipping,
        "total": subtotal + shipping,
        "free_shipping_from": settings.STORE_FREE_SHIPPING_FROM,
        "away_from_free_shipping": max(Decimal("0.00"), Decimal(settings.STORE_FREE_SHIPPING_FROM) - subtotal),
    }
