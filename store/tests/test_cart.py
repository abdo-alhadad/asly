"""The cart: adding a piece, the same size twice, and a piece that ran out."""

from django.test import TestCase
from django.urls import reverse

from .helpers import make_product


class CartTests(TestCase):
    def setUp(self):
        self.product = make_product()

    def add_to_cart(self, size="30"):
        return self.client.post(
            reverse("store:cart_add"), {"product_id": self.product.id, "size": size}
        )

    def test_adding_a_piece_puts_it_in_the_cart(self):
        response = self.client.post(
            reverse("store:cart_add"),
            {"product_id": self.product.id, "size": "30"},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.session["asly_cart"][f"{self.product.id}:30"]["qty"], 1)

    def test_same_size_adds_to_the_existing_line(self):
        self.add_to_cart()
        self.add_to_cart()
        cart = self.client.session["asly_cart"]
        self.assertEqual(len(cart), 1)
        self.assertEqual(cart[f"{self.product.id}:30"]["qty"], 2)

    def test_out_of_stock_piece_is_refused(self):
        self.product.in_stock = False
        self.product.save(update_fields=["in_stock"])
        self.add_to_cart()
        self.assertNotIn("asly_cart", self.client.session)
