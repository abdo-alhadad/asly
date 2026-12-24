"""What the shop sells: five categories, and the pieces inside them."""

from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class CategoryQuerySet(models.QuerySet):
    """Lets a view ask for the categories with how many pieces each one holds."""

    def with_product_counts(self) -> "CategoryQuerySet":
        return self.annotate(product_count=models.Count("products"))


class Category(models.Model):
    """A shelf in the shop: Clothing, Jeans & Trousers, Sneakers, Watches, Accessories."""

    slug = models.SlugField(max_length=60, unique=True)
    name_en = models.CharField(max_length=80)
    name_ar = models.CharField(max_length=80)
    # Lower numbers come first in the header, the sidebar and the home page tiles.
    position = models.PositiveSmallIntegerField(default=0)

    objects = CategoryQuerySet.as_manager()

    class Meta:
        ordering = ["position", "name_en"]
        verbose_name_plural = "categories"

    def __str__(self) -> str:
        return self.name_en

    def get_absolute_url(self) -> str:
        """The collection page, already filtered to this category."""
        return f"{reverse('store:shop')}?cat={self.slug}"


class Product(models.Model):
    """One piece for sale, with its photo, price, sizes and badge."""

    BADGE_CHOICES = [
        ("", "No badge"),
        ("new", "New"),
        ("sale", "Sale"),
        ("bestseller", "Bestseller"),
    ]

    ORIGIN_CHOICES = [
        ("eg", "مصري"),
        ("imported", "مستورد"),
    ]

    slug = models.SlugField(max_length=80, unique=True)
    name_en = models.CharField(max_length=120)
    name_ar = models.CharField(max_length=120)
    description_en = models.TextField(blank=True)
    description_ar = models.TextField(blank=True)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    brand = models.CharField(
        max_length=60, blank=True, help_text="Label shown above the product name."
    )
    origin = models.CharField(
        max_length=10,
        choices=ORIGIN_CHOICES,
        default="imported",
        help_text="Egyptian or imported: the badge on the card and the filter on the collection page.",
    )
    price = models.DecimalField(
        max_digits=9, decimal_places=2, validators=[MinValueValidator(Decimal("0"))]
    )
    compare_price = models.DecimalField(
        max_digits=9,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Old price, shown struck through next to the current one.",
    )
    sizes = models.CharField(
        max_length=120,
        default="S,M,L,XL",
        help_text="Comma separated, in the order they should appear: 26,28,30,32,34",
    )
    in_stock = models.BooleanField(default=True)
    badge = models.CharField(max_length=20, choices=BADGE_CHOICES, blank=True, default="")
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=Decimal("4.5"))
    reviews = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(
        default=False, help_text="Shown in Our Collection on the home page."
    )
    image = models.ImageField(upload_to="products/", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_featured", "name_en"]
        indexes = [models.Index(fields=["category", "price"])]

    def __str__(self) -> str:
        return self.name_en

    def save(self, *args, **kwargs):
        """Fill in the URL slug from the English name the first time it is saved."""
        if not self.slug:
            self.slug = slugify(self.name_en)[:80]
        super().save(*args, **kwargs)

    def get_absolute_url(self) -> str:
        return reverse("store:product", args=[self.slug])

    @property
    def size_list(self) -> list[str]:
        """The sizes as a list, in the order they were typed."""
        return [size.strip() for size in self.sizes.split(",") if size.strip()]

    @property
    def on_sale(self) -> bool:
        """True when there is an old price and it is higher than the current one."""
        return bool(self.compare_price and self.compare_price > self.price)

    @property
    def discount_percent(self) -> int:
        """How much the price dropped, for the little "−20%" pill."""
        if not self.on_sale:
            return 0
        return int(round((1 - self.price / self.compare_price) * 100))

    @property
    def stars(self) -> str:
        """The rating as filled and empty stars: ★★★★☆."""
        full_stars = int(round(float(self.rating)))
        return "★" * full_stars + "☆" * (5 - full_stars)
