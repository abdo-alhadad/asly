"""The pages that simply have to render."""

from django.test import TestCase
from django.urls import reverse

from .helpers import make_product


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
