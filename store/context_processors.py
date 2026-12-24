"""STORE details and the cart count, available in every template."""

from django.conf import settings

from .cart import Cart


def storefront(request) -> dict:
    cart = Cart(request)
    return {
        "STORE": {
            "name": settings.STORE_NAME,
            "owner": settings.STORE_OWNER,
            "phone": settings.STORE_PHONE,
            "phone_intl": settings.STORE_PHONE_INTL,
            "city": settings.STORE_CITY,
            "country": settings.STORE_COUNTRY,
            "currency": settings.STORE_CURRENCY,
            "free_shipping_from": settings.STORE_FREE_SHIPPING_FROM,
            "shipping_fee": settings.STORE_SHIPPING_FEE,
        },
        "cart_count": len(cart),
    }
