"""The column order of the tuples in the category files, and to_dicts()."""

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
    """Turn the tuples into the dicts the seed command writes."""
    products = []
    for row in rows:
        product = dict(zip(PRODUCT_FIELDS, row))
        # An empty compare_price means "not on sale", not "costs nothing".
        product["compare_price"] = product["compare_price"] or None
        products.append(product)
    return products
