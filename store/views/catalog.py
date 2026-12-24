"""The collection page (filters, sorting, paging) and one product page."""

from django.core.paginator import Paginator
from django.db.models import Count, Max, Min
from django.shortcuts import get_object_or_404, render

from ..filters import ShopFilters
from ..models import Category, Product

PRODUCTS_PER_PAGE = 12
RELATED_COUNT = 4

# Used as the top of the price slider when the catalogue has no prices yet.
DEFAULT_PRICE_CEILING = 5000

# The origin checkboxes in the sidebar. The counts are added by the view.
ORIGIN_FILTERS = [
    {"code": "eg", "name_en": "Egyptian", "name_ar": "مصري"},
    {"code": "imported", "name_en": "Imported", "name_ar": "مستورد"},
]

# The sort menu. `order_by` is what the pieces are sorted by.
SORT_OPTIONS = [
    {
        "value": "default",
        "label_en": "Default",
        "label_ar": "افتراضي",
        "order_by": ("-is_featured", "name_en"),
    },
    {
        "value": "price-asc",
        "label_en": "Price: low to high",
        "label_ar": "السعر: من الأقل",
        "order_by": ("price", "name_en"),
    },
    {
        "value": "price-desc",
        "label_en": "Price: high to low",
        "label_ar": "السعر: من الأعلى",
        "order_by": ("-price", "name_en"),
    },
    {
        "value": "rating",
        "label_en": "Top rated",
        "label_ar": "الأعلى تقييمًا",
        "order_by": ("-rating", "-reviews"),
    },
    {
        "value": "new",
        "label_en": "Newest",
        "label_ar": "الأحدث",
        "order_by": ("-created_at",),
    },
]

SORT_ORDERS = {option["value"]: option["order_by"] for option in SORT_OPTIONS}
DEFAULT_SORT = "default"


def shop(request):
    """The collection page: the sidebar filters, sorting, and twelve pieces a page."""
    filters = ShopFilters.from_request(request)
    sort = request.GET.get("sort", DEFAULT_SORT)

    products = filters.apply(Product.objects.select_related("category").all())
    products = products.order_by(*SORT_ORDERS.get(sort, SORT_ORDERS[DEFAULT_SORT]))

    paginator = Paginator(products, PRODUCTS_PER_PAGE)
    page = paginator.get_page(request.GET.get("page"))

    # Everything except the page number, so the pager keeps the filters.
    params = request.GET.copy()
    params.pop("page", None)

    price_lo, price_hi = _price_bounds()

    return render(
        request,
        "store/shop.html",
        {
            "products": page.object_list,
            "page_obj": page,
            "querystring": params.urlencode(),
            "categories": Category.objects.with_product_counts().order_by("position"),
            "selected_categories": filters.categories,
            "origin_filters": _origin_filters_with_counts(),
            "selected_origins": filters.origins,
            "min_price": filters.min_price,
            "max_price": filters.max_price,
            "price_lo": price_lo,
            "price_hi": price_hi,
            "in_stock_only": filters.in_stock_only,
            "query": filters.query,
            "sort": sort,
            "sort_options": SORT_OPTIONS,
            "total_products": Product.objects.count(),
            "result_count": paginator.count,
            "active_category": _active_category(filters.categories),
        },
    )


def product_detail(request, slug):
    """One piece, plus a few others from the same category."""
    product = get_object_or_404(Product.objects.select_related("category"), slug=slug)
    related = Product.objects.filter(category=product.category).exclude(id=product.id)[
        :RELATED_COUNT
    ]
    return render(request, "store/product.html", {"product": product, "related": related})


def _price_bounds() -> tuple[int, int]:
    """The cheapest and the dearest price in the catalogue, for the slider's two ends."""
    bounds = Product.objects.aggregate(lo=Min("price"), hi=Max("price"))
    lowest = int(bounds["lo"] or 0)
    highest = int(bounds["hi"] or DEFAULT_PRICE_CEILING) + 1
    return lowest, highest


def _origin_filters_with_counts() -> list[dict]:
    """The two origin checkboxes, each with how many pieces carry that badge."""
    counts = dict(Product.objects.values_list("origin").annotate(total=Count("id")))
    return [{**row, "count": counts.get(row["code"], 0)} for row in ORIGIN_FILTERS]


def _active_category(selected_categories: tuple[str, ...]) -> Category | None:
    """The category to put in the toolbar title, when exactly one is ticked."""
    if len(selected_categories) != 1:
        return None
    return Category.objects.filter(slug=selected_categories[0]).first()
