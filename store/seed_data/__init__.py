"""The starting catalogue: five categories, 67 pieces.

Each category file lists its pieces as plain tuples; `fields.py` gives the
column order. `brand` is the label on the card, `origin` says whether the piece
is Egyptian ("eg") or imported, and `image_file` names a photo in
store/static/store/img/products/ that `manage.py seed` copies into MEDIA_ROOT so
the owner can replace it from the admin later.

Every photo is real photography (Pexels, free licence), cropped 4:5 on a neutral
studio background, and shows the piece it is captioned as. Flat lay, hanger and
mannequin shots are preferred; the few model shots are fully clothed.
"""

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
