"""The collection page: the category, price and search filters, and sorting."""

from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .helpers import make_category, make_product


class ShopTests(TestCase):
    def setUp(self):
        self.denim = make_category(slug="denim", name_en="Denim", name_ar="جينز")
        self.watches = make_category(slug="watches", name_en="Watches", name_ar="ساعات")
        make_product(
            slug="cheap-jeans", name_en="Cheap Jeans", category=self.denim, price=Decimal("500.00")
        )
        make_product(
            slug="dear-jeans", name_en="Dear Jeans", category=self.denim, price=Decimal("2000.00")
        )
        make_product(
            slug="a-watch",
            name_en="A Watch",
            category=self.watches,
            price=Decimal("900.00"),
            sizes="40 mm",
        )

    def shop_slugs(self, **params) -> list[str]:
        response = self.client.get(reverse("store:shop"), params)
        return [product.slug for product in response.context["products"]]

    def test_category_filter(self):
        self.assertEqual(self.shop_slugs(cat="watches"), ["a-watch"])

    def test_price_filter(self):
        self.assertEqual(self.shop_slugs(min="800", max="1500"), ["a-watch"])

    def test_sorting_by_price(self):
        self.assertEqual(
            self.shop_slugs(sort="price-asc"), ["cheap-jeans", "a-watch", "dear-jeans"]
        )

    def test_search_by_name(self):
        self.assertEqual(self.shop_slugs(q="watch"), ["a-watch"])
