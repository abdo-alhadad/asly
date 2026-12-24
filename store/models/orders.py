"""Orders: what a customer asked for, kept even after the piece is gone."""

from decimal import Decimal

from django.db import models

from .catalog import Product


class Order(models.Model):
    """One order, placed with cash on delivery. Nothing is charged online."""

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

    # The four steps the customer sees on the tracking page, in order.
    TRACKED_STATUSES = [STATUS_NEW, STATUS_CONFIRMED, STATUS_SHIPPED, STATUS_DELIVERED]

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
        """How many pieces in total, counting quantities."""
        return sum(item.quantity for item in self.items.all())

    def status_index(self) -> int:
        """Where the order sits on the four-step track; -1 for a cancelled order."""
        if self.status not in self.TRACKED_STATUSES:
            return -1
        return self.TRACKED_STATUSES.index(self.status)


class OrderItem(models.Model):
    """One line of an order: the piece, the size and the price at the time."""

    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    # Kept as a link for the record, but the order survives the product being deleted.
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True)
    name = models.CharField(max_length=160)
    size = models.CharField(max_length=40, blank=True)
    unit_price = models.DecimalField(max_digits=9, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self) -> str:
        return f"{self.quantity} × {self.name}"

    @property
    def line_total(self) -> Decimal:
        """Price times quantity for this line."""
        return self.unit_price * self.quantity
