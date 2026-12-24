"""The shop's own numbers. Change the shop here, not in the templates."""

from .env import env

STORE_NAME = env("STORE_NAME", "ASLY")
STORE_OWNER = env("STORE_OWNER", "Abdo Al-Hadad")
STORE_PHONE = env("STORE_PHONE", "01019018111")
STORE_PHONE_INTL = env("STORE_PHONE_INTL", "+201019018111")
STORE_CITY = env("STORE_CITY", "Damietta")
STORE_COUNTRY = env("STORE_COUNTRY", "Egypt")
STORE_CURRENCY = env("STORE_CURRENCY", "EGP")

# Delivery: charged below the threshold, free from it upwards.
STORE_FREE_SHIPPING_FROM = int(env("STORE_FREE_SHIPPING_FROM", "1500"))
STORE_SHIPPING_FEE = int(env("STORE_SHIPPING_FEE", "75"))

# Orders are numbered PREFIX-1000, 1001, 1002 ...
STORE_ORDER_PREFIX = env("STORE_ORDER_PREFIX", "ASLY")

# Order tracking asks for the order number plus the phone that placed it, so a
# guessed number alone never shows someone else's address. Guesses are capped.
STORE_LOOKUP_MAX_TRIES = int(env("STORE_LOOKUP_MAX_TRIES", "8"))
STORE_LOOKUP_WINDOW_MINUTES = int(env("STORE_LOOKUP_WINDOW_MINUTES", "10"))
