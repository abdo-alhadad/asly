"""`python manage.py seed` — categories, products and their photos.

Safe to run twice: it updates what exists instead of duplicating it.
"""
import shutil
from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from store.models import Category, Product
from store.seed_data import CATEGORIES, PRODUCTS

SOURCE_IMAGES = Path(__file__).resolve().parents[2] / "static" / "store" / "img" / "products"


class Command(BaseCommand):
    help = "Create the five categories and the starting products."

    def handle(self, *args, **options):
        media_products = Path(settings.MEDIA_ROOT) / "products"
        media_products.mkdir(parents=True, exist_ok=True)

        for row in CATEGORIES:
            Category.objects.update_or_create(slug=row["slug"], defaults=row)
        self.stdout.write(f"categories: {Category.objects.count()}")

        for row in PRODUCTS:
            data = dict(row)
            image_file = data.pop("image_file", "")
            category = Category.objects.get(slug=data.pop("category"))
            slug = data.pop("slug")
            product, created = Product.objects.update_or_create(
                slug=slug, defaults={**data, "category": category}
            )
            if image_file:
                source = SOURCE_IMAGES / image_file
                target = media_products / image_file
                if source.exists():
                    shutil.copy2(source, target)
                if target.exists() and not product.image:
                    product.image.name = f"products/{image_file}"
                    product.save(update_fields=["image"])
            self.stdout.write(f"{'created' if created else 'updated'}: {product.name_en}")

        wanted = {row["slug"] for row in PRODUCTS}
        stale = Product.objects.exclude(slug__in=wanted)
        if stale.exists():
            removed = stale.count()
            stale.delete()
            self.stdout.write(f"removed {removed} products that are no longer in the catalogue")

        self.stdout.write(self.style.SUCCESS(f"products: {Product.objects.count()}"))
