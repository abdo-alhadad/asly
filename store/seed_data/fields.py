"""The shape of one product row, and how a row becomes a dict.

Each category file lists its pieces as plain tuples in this column order, so a
row fits on a few lines and is easy to read down the column:

    slug, name_en, name_ar, category, brand, origin, price, sizes, badge,
    compare_price, rating, reviews, is_featured, image_file,
    description_en, description_ar
"""

PRODUCT_FIELDS = (
    "slug",
    "name_en",
    "name_ar",
    "category",
    "brand",
    "origin",
    "price",
    "sizes",
    "badge",
    "compare_price",
    "rating",
    "reviews",
    "is_featured",
    "image_file",
    "description_en",
    "description_ar",
)


def to_dicts(rows: list[tuple]) -> list[dict]:
    """Turn the tuples into the named dicts the seed command writes to the database."""
    products = []
    for row in rows:
        product = dict(zip(PRODUCT_FIELDS, row))
        # An empty compare_price means "not on sale", not "costs nothing".
        product["compare_price"] = product["compare_price"] or None
        products.append(product)
    return products
