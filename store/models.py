"""ASLY models: catalogue, cart-free orders, order items."""
from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Category(models.Model):
    slug = models.SlugField(max_length=60, unique=True)
    name_en = models.CharField(max_length=80)
    name_ar = models.CharField(max_length=80)
    position = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["position", "name_en"]
        verbose_name_plural = "categories"

    def __str__(self) -> str:
        return self.name_en

    def get_absolute_url(self) -> str:
        return f"{reverse('store:shop')}?cat={self.slug}"


class Product(models.Model):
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
    brand = models.CharField(max_length=60, blank=True, help_text="Label shown above the product name.")
    origin = models.CharField(
        max_length=10, choices=ORIGIN_CHOICES, default="imported",
        help_text="Egyptian or imported: the badge on the card and the filter on the collection page.",
    )
    price = models.DecimalField(max_digits=9, decimal_places=2, validators=[MinValueValidator(Decimal("0"))])
    compare_price = models.DecimalField(
        max_digits=9, decimal_places=2, null=True, blank=True,
        help_text="Old price, shown struck through next to the current one.",
    )
    sizes = models.CharField(
        max_length=120, default="S,M,L,XL",
        help_text="Comma separated, in the order they should appear: 26,28,30,32,34",
    )
    in_stock = models.BooleanField(default=True)
    badge = models.CharField(max_length=20, choices=BADGE_CHOICES, blank=True, default="")
    rating = models.DecimalField(max_digits=2, decimal_places=1, default=Decimal("4.5"))
    reviews = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False, help_text="Shown in Our Collection on the home page.")
    image = models.ImageField(upload_to="products/", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-is_featured", "name_en"]
        indexes = [models.Index(fields=["category", "price"])]

    def __str__(self) -> str:
        return self.name_en

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name_en)[:80]
        super().save(*args, **kwargs)

    def get_absolute_url(self) -> str:
        return reverse("store:product", args=[self.slug])

    @property
    def size_list(self) -> list[str]:
        return [s.strip() for s in self.sizes.split(",") if s.strip()]

    @property
    def on_sale(self) -> bool:
        return bool(self.compare_price and self.compare_price > self.price)

    @property
    def discount_percent(self) -> int:
        if not self.on_sale:
            return 0
        return int(round((1 - self.price / self.compare_price) * 100))

    @property
    def stars(self) -> str:
        full = int(round(float(self.rating)))
        return "★" * full + "☆" * (5 - full)


class Order(models.Model):
    STATUS_NEW = "new"
    STATUS_CONFIRMED = "confirmed"
    STATUS_SHIPPED = "shipped"
    STATUS_DELIVERED = "delivered"
    STATUS_CANCELLED = "cancelled"
    STATUS_CHOICES = [
        (STATUS_NEW, "New"),
        (STATUS_CONFIRMED, "Confirmed"),
        (STATUS_SHIPPED, "Shipped"),
        (STATUS_DELIVERED, "Delivered"),
        (STATUS_CANCELLED, "Cancelled"),
    ]

    number = models.CharField(max_length=20, unique=True, editable=False)
    customer_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20, db_index=True)
    city = models.CharField(max_length=80)
    address = models.TextField()
    notes = models.TextField(blank=True)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    shipping = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.number} — {self.customer_name}"

    @property
    def item_count(self) -> int:
        return sum(item.quantity for item in self.items.all())

    def status_index(self) -> int:
        """Where the order sits on the 4-step track (new → confirmed → shipped → delivered)."""
        order = [self.STATUS_NEW, self.STATUS_CONFIRMED, self.STATUS_SHIPPED, self.STATUS_DELIVERED]
        return order.index(self.status) if self.status in order else -1


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=160)
    size = models.CharField(max_length=40, blank=True)
    unit_price = models.DecimalField(max_digits=9, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self) -> str:
        return f"{self.quantity} × {self.name}"

    @property
    def line_total(self) -> Decimal:
        return self.unit_price * self.quantity
