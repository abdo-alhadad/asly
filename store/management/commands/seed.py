"""`python manage.py seed` — the categories, the pieces, and their photos.

Safe to run twice: it updates what already exists instead of duplicating it,
and it removes pieces that are no longer listed in `store/seed_data/`.
"""

import shutil
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from store.models import Category, Product
from store.seed_data import CATEGORIES, PRODUCTS

# The photos that ship with the repo: store/static/store/img/products/
SOURCE_IMAGES = Path(__file__).resolve().parents[2] / "static" / "store" / "img" / "products"


class Command(BaseCommand):
    help = "Create the five categories and the starting products."

    def handle(self, *args, **options):
        media_products = Path(settings.MEDIA_ROOT) / "products"
        media_products.mkdir(parents=True, exist_ok=True)

        self._write_categories()
        for row in PRODUCTS:
            self._write_product(row, media_products)
        self._remove_pieces_no_longer_listed()

        self.stdout.write(self.style.SUCCESS(f"products: {Product.objects.count()}"))

    def _write_categories(self) -> None:
        """Create the five categories, or update them when they already exist."""
        for row in CATEGORIES:
            Category.objects.update_or_create(slug=row["slug"], defaults=row)
        self.stdout.write(f"categories: {Category.objects.count()}")

    def _write_product(self, row: dict, media_products: Path) -> None:
        """Create or update one piece, and copy its photo into MEDIA_ROOT."""
        data = dict(row)
        image_file = data.pop("image_file", "")
        category = Category.objects.get(slug=data.pop("category"))
        slug = data.pop("slug")

        product, created = Product.objects.update_or_create(
            slug=slug, defaults={**data, "category": category}
        )
        if image_file:
            self._copy_photo(product, image_file, media_products)

        self.stdout.write(f"{'created' if created else 'updated'}: {product.name_en}")

    def _copy_photo(self, product: Product, image_file: str, media_products: Path) -> None:
        """Put the committed photo into MEDIA_ROOT and point the piece at it."""
        source = SOURCE_IMAGES / image_file
        target = media_products / image_file

        if source.exists():
            shutil.copy2(source, target)
        # Only set it once: a photo uploaded in the admin is left alone.
        if target.exists() and not product.image:
            product.image.name = f"products/{image_file}"
            product.save(update_fields=["image"])

    def _remove_pieces_no_longer_listed(self) -> None:
        """Delete pieces that used to be in the catalogue and no longer are."""
        listed_slugs = {row["slug"] for row in PRODUCTS}
        stale = Product.objects.exclude(slug__in=listed_slugs)
        if not stale.exists():
            return
        removed = stale.count()
        stale.delete()
        self.stdout.write(f"removed {removed} products that are no longer in the catalogue")
