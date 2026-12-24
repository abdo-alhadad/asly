"""The cart: look at it, add a piece, change a quantity, remove a line."""

from django.contrib import messages
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from ..cart import Cart
from ..models import Product
from ..pricing import totals

# The quantity boxes on the cart page are named qty-<line key>.
QUANTITY_FIELD_PREFIX = "qty-"


def cart_detail(request):
    """The cart page: every line, plus the money summary."""
    cart = Cart(request)
    return render(request, "store/cart.html", {"lines": cart.items(), **totals(cart.subtotal)})


@require_POST
def cart_add(request):
    """Add a piece (and a size) to the cart, then go back where the customer was."""
    cart = Cart(request)
    product = get_object_or_404(Product, id=request.POST.get("product_id"))
    size = request.POST.get("size", "").strip()

    if not product.in_stock:
        messages.error(request, "That piece is out of stock right now.")
        return redirect(product)

    cart.add(product, size)
    messages.success(request, f"{product.name_en} added to your cart.")

    if request.POST.get("buy_now") == "1":
        return redirect("store:checkout")
    return HttpResponseRedirect(request.POST.get("next") or reverse("store:cart"))


@require_POST
def cart_update(request):
    """Save every quantity box that was changed."""
    cart = Cart(request)
    for field_name in list(request.POST.keys()):
        if not field_name.startswith(QUANTITY_FIELD_PREFIX):
            continue
        line_key = field_name[len(QUANTITY_FIELD_PREFIX) :]
        try:
            quantity = int(request.POST[field_name])
        except ValueError:
            continue
        cart.set_quantity(line_key, quantity)
    return redirect("store:cart")


@require_POST
def cart_remove(request):
    """Drop one line from the cart."""
    Cart(request).remove(request.POST.get("key", ""))
    return redirect("store:cart")
