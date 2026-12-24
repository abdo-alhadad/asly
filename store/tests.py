"""Tests: prices, cart, checkout writing an order, tracking, shop filters."""
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Category, Order, Product
from .pricing import shipping_for, totals


def make_product(**kwargs):
    category = kwargs.pop("category", None) or Category.objects.create(
        slug="denim", name_en="Jeans & Trousers", name_ar="جينز وبناطيل"
    )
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


class PricingTests(TestCase):
    def test_delivery_is_charged_below_the_threshold(self):
        self.assertEqual(shipping_for(Decimal("400.00")), Decimal("75"))

    def test_delivery_is_free_from_the_threshold(self):
        self.assertEqual(shipping_for(Decimal("1500.00")), Decimal("0"))

    def test_totals_add_delivery(self):
        money = totals(Decimal("1000.00"))
        self.assertEqual(money["total"], Decimal("1075.00"))
        self.assertEqual(money["away_from_free_shipping"], Decimal("500.00"))

    def test_empty_cart_has_no_delivery(self):
        self.assertEqual(shipping_for(Decimal("0")), Decimal("0"))


class CartTests(TestCase):
    def setUp(self):
        self.product = make_product()

    def test_adding_a_piece_puts_it_in_the_cart(self):
        response = self.client.post(
            reverse("store:cart_add"),
            {"product_id": self.product.id, "size": "30"},
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.session["asly_cart"][f"{self.product.id}:30"]["qty"], 1)

    def test_same_size_adds_to_the_existing_line(self):
        for _ in range(2):
            self.client.post(
                reverse("store:cart_add"), {"product_id": self.product.id, "size": "30"}
            )
        cart = self.client.session["asly_cart"]
        self.assertEqual(len(cart), 1)
        self.assertEqual(cart[f"{self.product.id}:30"]["qty"], 2)

    def test_out_of_stock_piece_is_refused(self):
        self.product.in_stock = False
        self.product.save(update_fields=["in_stock"])
        self.client.post(reverse("store:cart_add"), {"product_id": self.product.id, "size": "30"})
        self.assertNotIn("asly_cart", self.client.session)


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
        self.assertEqual(self.client.session.get("asly_cart"), None)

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
        self.order.items.create(product=product, name=product.name_en, size="30", unit_price=product.price, quantity=1)

    def test_right_number_and_phone_shows_the_order(self):
        response = self.client.post(reverse("store:track"), {"number": "asly-1001", "phone": "01019018111"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["order"], self.order)

    def test_wrong_phone_shows_nothing(self):
        response = self.client.post(reverse("store:track"), {"number": "ASLY-1001", "phone": "01000000000"})
        self.assertIsNone(response.context["order"])

    def test_order_number_alone_is_not_enough(self):
        response = self.client.post(reverse("store:track"), {"number": "ASLY-1001", "phone": ""})
        self.assertIsNone(response.context["order"])


class ShopTests(TestCase):
    def setUp(self):
        self.denim = Category.objects.create(slug="denim", name_en="Denim", name_ar="جينز")
        self.watches = Category.objects.create(slug="watches", name_en="Watches", name_ar="ساعات")
        make_product(slug="cheap-jeans", name_en="Cheap Jeans", category=self.denim, price=Decimal("500.00"))
        make_product(slug="dear-jeans", name_en="Dear Jeans", category=self.denim, price=Decimal("2000.00"))
        make_product(slug="a-watch", name_en="A Watch", category=self.watches, price=Decimal("900.00"), sizes="40 mm")

    def test_category_filter(self):
        response = self.client.get(reverse("store:shop"), {"cat": "watches"})
        self.assertEqual([p.slug for p in response.context["products"]], ["a-watch"])

    def test_price_filter(self):
        response = self.client.get(reverse("store:shop"), {"min": "800", "max": "1500"})
        self.assertEqual([p.slug for p in response.context["products"]], ["a-watch"])

    def test_sorting_by_price(self):
        response = self.client.get(reverse("store:shop"), {"sort": "price-asc"})
        self.assertEqual([p.slug for p in response.context["products"]], ["cheap-jeans", "a-watch", "dear-jeans"])

    def test_search_by_name(self):
        response = self.client.get(reverse("store:shop"), {"q": "watch"})
        self.assertEqual([p.slug for p in response.context["products"]], ["a-watch"])


class PageTests(TestCase):
    def setUp(self):
        self.product = make_product()

    def test_home_page_renders(self):
        self.assertEqual(self.client.get(reverse("store:home")).status_code, 200)

    def test_product_page_renders(self):
        response = self.client.get(self.product.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name_en)

    def test_about_and_track_pages_render(self):
        self.assertEqual(self.client.get(reverse("store:about")).status_code, 200)
        self.assertEqual(self.client.get(reverse("store:track")).status_code, 200)
