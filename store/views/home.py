from django.conf import settings
from django.shortcuts import render

from ..content import CATEGORY_TILE_FALLBACK, CATEGORY_TILES, HERO_SLIDES, HOME_VALUES
from ..models import Category, Product

FEATURED_COUNT = 8


def home(request):
    return render(
        request,
        "store/home.html",
        {
            "slides": HERO_SLIDES,
            "tiles": _category_tiles(),
            "featured": _featured_products(),
            "values": _reassurance_strip(),
        },
    )


def _category_tiles() -> list[dict]:
    tiles = []
    for category in Category.objects.with_product_counts().order_by("position"):
        tiles.append(
            {
                "slug": category.slug,
                "name_en": category.name_en,
                "name_ar": category.name_ar,
                "count": category.product_count,
                "image": CATEGORY_TILES.get(category.slug, CATEGORY_TILE_FALLBACK),
            }
        )
    return tiles


def _featured_products() -> list[Product]:
    """Featured pieces, topped up with any others until there are eight."""
    featured = list(
        Product.objects.filter(is_featured=True).select_related("category")[:FEATURED_COUNT]
    )
    if len(featured) < FEATURED_COUNT:
        chosen_ids = [product.id for product in featured]
        extra = Product.objects.exclude(id__in=chosen_ids)[: FEATURED_COUNT - len(featured)]
        featured += list(extra)
    return featured


def _reassurance_strip() -> list[dict]:
    """The four promises, with the shop's city filled in."""
    return [
        {
            "title_en": value["title_en"],
            "title_ar": value["title_ar"],
            "text_en": value["text_en"].format(city=settings.STORE_CITY),
            "text_ar": value["text_ar"].format(city=settings.STORE_CITY),
        }
        for value in HOME_VALUES
    ]
