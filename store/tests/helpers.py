from decimal import Decimal

from store.models import Category, Product


def make_category(**kwargs) -> Category:
    defaults = {"slug": "denim", "name_en": "Jeans & Trousers", "name_ar": "جينز وبناطيل"}
    defaults.update(kwargs)
    return Category.objects.create(**defaults)


def make_product(**kwargs) -> Product:
    category = kwargs.pop("category", None) or Category.objects.filter(slug="denim").first()
    if category is None:
        category = make_category()
    defaults = {
        "slug": "test-jeans",
        "name_en": "Test Jeans",
        "name_ar": "بنطلون تجربة",
        "category": category,
        "price": Decimal("1000.00"),
        "sizes": "28,30,32",
        "in_stock": True,
        "reviews": 3,
    }
    defaults.update(kwargs)
    return Product.objects.create(**defaults)
