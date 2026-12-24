"""The money rules: when delivery is charged, and what the total comes to."""

from decimal import Decimal

from django.test import TestCase

from store.pricing import shipping_for, totals


class ShippingTests(TestCase):
    def test_delivery_is_charged_below_the_threshold(self):
        self.assertEqual(shipping_for(Decimal("400.00")), Decimal("75"))

    def test_delivery_is_free_from_the_threshold(self):
        self.assertEqual(shipping_for(Decimal("1500.00")), Decimal("0"))

    def test_empty_cart_has_no_delivery(self):
        self.assertEqual(shipping_for(Decimal("0")), Decimal("0"))


class TotalsTests(TestCase):
    def test_totals_add_delivery(self):
        money = totals(Decimal("1000.00"))
        self.assertEqual(money["total"], Decimal("1075.00"))
        self.assertEqual(money["away_from_free_shipping"], Decimal("500.00"))
