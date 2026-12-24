"""The collection page filters, read once from the address bar.

The sidebar keeps everything in the query string (`?cat=denim&origin=eg&min=500`),
so a filtered page can be linked, bookmarked and reloaded without losing it.
"""

from dataclasses import dataclass
from decimal import Decimal

from django.db.models import Q, QuerySet

from .pricing import parse_price


@dataclass(frozen=True)
class ShopFilters:
    """What the customer ticked in the sidebar."""

    categories: tuple[str, ...] = ()
    origins: tuple[str, ...] = ()
    min_price: Decimal | None = None
    max_price: Decimal | None = None
    in_stock_only: bool = False
    query: str = ""

    @classmethod
    def from_request(cls, request) -> "ShopFilters":
        """Read every filter out of the query string in one go."""
        return cls(
            categories=tuple(slug for slug in request.GET.getlist("cat") if slug),
            origins=tuple(origin for origin in request.GET.getlist("origin") if origin),
            min_price=parse_price(request.GET.get("min")),
            max_price=parse_price(request.GET.get("max")),
            in_stock_only=request.GET.get("stock") == "1",
            query=(request.GET.get("q") or "").strip(),
        )

    def apply(self, products: QuerySet) -> QuerySet:
        """Narrow the queryset down to the pieces that pass every ticked filter."""
        if self.categories:
            products = products.filter(category__slug__in=self.categories)
        if self.origins:
            products = products.filter(origin__in=self.origins)
        if self.min_price is not None:
            products = products.filter(price__gte=self.min_price)
        if self.max_price is not None:
            products = products.filter(price__lte=self.max_price)
        if self.in_stock_only:
            products = products.filter(in_stock=True)
        if self.query:
            products = products.filter(
                Q(name_en__icontains=self.query)
                | Q(name_ar__icontains=self.query)
                | Q(description_en__icontains=self.query)
            )
        return products
