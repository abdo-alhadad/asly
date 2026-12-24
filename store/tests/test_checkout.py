"""Checkout: an order is written with its lines, and bad input is refused."""

from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from store.models import Order

from .helpers import make_product


class CheckoutTests(TestCase):
    def setUp(self):
        self.product = make_product()

    def add_to_cart(self):
        self.client.post(reverse("store:cart_add"), {"product_id": self.product.id, "size": "30"})

    def test_checkout_writes_an_order_with_its_items(self):
        self.add_to_cart()
        response = self.client.post(
            reverse("store:checkout"),
            {
                "customer_name": "Abdo Al-Hadad",
                "phone": "01019018111",
                "city": "Damietta",
                "address": "Street 1, building 2",
                "notes": "",
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        order = Order.objects.get()
        self.assertEqual(order.customer_name, "Abdo Al-Hadad")
        self.assertEqual(order.items.count(), 1)
        self.assertEqual(order.subtotal, Decimal("1000.00"))
        self.assertEqual(order.total, Decimal("1075.00"))
        self.assertTrue(order.number.startswith("ASLY-"))
        self.assertEqual(order.status, Order.STATUS_NEW)
        self.assertIsNone(self.client.session.get("asly_cart"))

    def test_bad_phone_keeps_the_customer_on_the_form(self):
        self.add_to_cart()
        response = self.client.post(
            reverse("store:checkout"),
            {"customer_name": "Abdo", "phone": "123", "city": "Damietta", "address": "x"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Order.objects.exists())
        self.assertIn("phone", response.context["form"].errors)

    def test_empty_cart_does_not_reach_checkout(self):
        response = self.client.get(reverse("store:checkout"))
        self.assertRedirects(response, reverse("store:shop"))
