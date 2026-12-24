"""The admin: the shop owner's screens for the catalogue and the orders."""

from django.contrib import admin
from django.utils.html import format_html

from .models import Category, Order, OrderItem, Product

# How tall the little photo in the product list is, in pixels.
THUMBNAIL_HEIGHT = 64


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """The five shelves. Drag the position numbers to reorder them."""

    list_display = ("name_en", "name_ar", "slug", "position", "product_total")
    list_editable = ("position",)
    prepopulated_fields = {"slug": ("name_en",)}
    search_fields = ("name_en", "name_ar")

    @admin.display(description="Products")
    def product_total(self, obj):
        return obj.products.count()


class ProductPhotoMixin:
    """A small preview of the photo, so the list is easy to scan."""

    @admin.display(description="Photo")
    def thumb(self, obj):
        if not obj.image:
            return "—"
        return format_html(
            '<img src="{}" style="height:{}px;border-radius:4px" alt="">',
            obj.image.url,
            THUMBNAIL_HEIGHT,
        )


@admin.register(Product)
class ProductAdmin(ProductPhotoMixin, admin.ModelAdmin):
    """Every piece: name, brand, origin, price, stock and photo."""

    list_display = (
        "thumb",
        "name_en",
        "brand",
        "origin",
        "category",
        "price",
        "compare_price",
        "in_stock",
        "badge",
        "is_featured",
    )
    list_editable = ("price", "in_stock", "badge", "is_featured")
    list_filter = ("origin", "category", "in_stock", "badge", "is_featured")
    search_fields = ("name_en", "name_ar", "brand", "description_en")
    prepopulated_fields = {"slug": ("name_en",)}
    fieldsets = (
        ("Name", {"fields": ("name_en", "name_ar", "slug", "category", "brand", "origin")}),
        ("Copy", {"fields": ("description_en", "description_ar")}),
        ("Price", {"fields": ("price", "compare_price")}),
        ("Stock and sizes", {"fields": ("sizes", "in_stock")}),
        ("Merchandising", {"fields": ("badge", "rating", "reviews", "is_featured")}),
        ("Photo", {"fields": ("image", "thumb")}),
    )
    readonly_fields = ("thumb",)


class OrderItemInline(admin.TabularInline):
    """The lines of an order, shown inside the order itself."""

    model = OrderItem
    extra = 0
    can_delete = False
    readonly_fields = ("product", "name", "size", "unit_price", "quantity", "line_total")
    fields = readonly_fields

    @admin.display(description="Line total")
    def line_total(self, obj):
        return obj.line_total if obj.pk else "—"


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """The orders that came in. Change the status here and the customer sees it on /track/."""

    list_display = ("number", "customer_name", "phone", "city", "total", "status", "created_at")
    list_filter = ("status", "created_at", "city")
    search_fields = ("number", "customer_name", "phone")
    list_editable = ("status",)
    date_hierarchy = "created_at"
    inlines = [OrderItemInline]
    readonly_fields = ("number", "subtotal", "shipping", "total", "created_at", "updated_at")
    fieldsets = (
        ("Order", {"fields": ("number", "status", "created_at", "updated_at")}),
        ("Customer", {"fields": ("customer_name", "phone", "city", "address", "notes")}),
        ("Money", {"fields": ("subtotal", "shipping", "total")}),
    )
