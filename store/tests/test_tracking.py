"""Tracking: the right number and phone, a wrong phone, and no phone at all."""

from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from store.models import Order

from .helpers import make_product


class TrackingTests(TestCase):
    def setUp(self):
        product = make_product()
        self.order = Order.objects.create(
            number="ASLY-1001",
            customer_name="Abdo",
            phone="01019018111",
            city="Damietta",
            address="Street 1",
            subtotal=Decimal("1000.00"),
            shipping=Decimal("75.00"),
            total=Decimal("1075.00"),
        )
        self.order.items.create(
            product=product,
            name=product.name_en,
            size="30",
            unit_price=product.price,
            quantity=1,
        )

    def test_right_number_and_phone_shows_the_order(self):
        response = self.client.post(
            reverse("store:track"), {"number": "asly-1001", "phone": "01019018111"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["order"], self.order)

    def test_wrong_phone_shows_nothing(self):
        response = self.client.post(
            reverse("store:track"), {"number": "ASLY-1001", "phone": "01000000000"}
        )
        self.assertIsNone(response.context["order"])

    def test_order_number_alone_is_not_enough(self):
        response = self.client.post(reverse("store:track"), {"number": "ASLY-1001", "phone": ""})
        self.assertIsNone(response.context["order"])
