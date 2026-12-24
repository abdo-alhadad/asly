"""Money: subtotal, delivery, total.

One place only, so the cart, the checkout page and the order record can never
disagree about what the customer owes.
"""

from decimal import Decimal, InvalidOperation

from django.conf import settings


def parse_price(value: str | None) -> Decimal | None:
    """A price typed in the address bar, or None when it is missing or not a number."""
    try:
        return Decimal(value)
    except (TypeError, InvalidOperation):
        return None


def shipping_for(subtotal: Decimal) -> Decimal:
    """Delivery is free from the threshold upwards, and on an empty cart."""
    if subtotal <= 0:
        return Decimal("0.00")
    if subtotal >= settings.STORE_FREE_SHIPPING_FROM:
        return Decimal("0.00")
    return Decimal(settings.STORE_SHIPPING_FEE)


def totals(subtotal: Decimal) -> dict:
    """Everything a page needs to show the money: the three amounts plus the free-delivery nudge."""
    shipping = shipping_for(subtotal)
    free_from = Decimal(settings.STORE_FREE_SHIPPING_FROM)
    return {
        "subtotal": subtotal,
        "shipping": shipping,
        "total": subtotal + shipping,
        "free_shipping_from": settings.STORE_FREE_SHIPPING_FROM,
        "away_from_free_shipping": max(Decimal("0.00"), free_from - subtotal),
    }
