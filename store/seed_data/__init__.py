"""The starting catalogue: 67 pieces, one file per category. Photos are local."""

from .accessories import ROWS as ACCESSORY_ROWS
from .categories import APPAREL, CATEGORIES, DENIM_SIZES, ONE, ORIGINS, SHOE_SIZES
from .clothing import ROWS as CLOTHING_ROWS
from .denim import ROWS as DENIM_ROWS
from .fields import to_dicts
from .sneakers import ROWS as SNEAKER_ROWS
from .watches import ROWS as WATCH_ROWS

# Every piece, in the order the seed command writes them.
ROWS = CLOTHING_ROWS + DENIM_ROWS + SNEAKER_ROWS + WATCH_ROWS + ACCESSORY_ROWS

PRODUCTS = to_dicts(ROWS)

__all__ = [
    "APPAREL",
    "CATEGORIES",
    "DENIM_SIZES",
    "ONE",
    "ORIGINS",
    "PRODUCTS",
    "ROWS",
    "SHOE_SIZES",
]
