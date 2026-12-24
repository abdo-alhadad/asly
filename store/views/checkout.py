"""Checkout: turn the cart into an order, then show the customer its number."""

from django.conf import settings
from django.contrib import messages
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from ..cart import Cart
from ..forms import CheckoutForm
from ..models import Order, OrderItem
from ..pricing import totals

# Orders are numbered ASLY-1000, ASLY-1001 ... The database id gives the last part.
FIRST_ORDER_NUMBER = 1000

# Remembers the order just placed, so the next page can show it.
LAST_ORDER_SESSION_KEY = "last_order_id"


def checkout(request):
    """The checkout form, and placing the order when it is valid."""
    cart = Cart(request)
    lines = cart.items()
    if not lines:
        messages.info(request, "Your cart is empty.")
        return redirect("store:shop")

    money = totals(cart.subtotal)

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = _place_order(form, lines, money)
            cart.clear()
            request.session[LAST_ORDER_SESSION_KEY] = order.id
            return redirect("store:order_success")
    else:
        form = CheckoutForm()

    return render(request, "store/checkout.html", {"form": form, "lines": lines, **money})


def order_success(request):
    """The page right after checkout: the order number and what was in it."""
    order_id = request.session.get(LAST_ORDER_SESSION_KEY)
    if not order_id:
        return redirect("store:shop")
    order = get_object_or_404(Order.objects.prefetch_related("items"), id=order_id)
    return render(request, "store/order_success.html", {"order": order})


def _place_order(form: CheckoutForm, lines: list[dict], money: dict) -> Order:
    """Write the order and its lines together, then give the order its number."""
    with transaction.atomic():
        order = Order.objects.create(
            number="",
            customer_name=form.cleaned_data["customer_name"],
            phone=form.cleaned_data["phone"],
            city=form.cleaned_data["city"],
            address=form.cleaned_data["address"],
            notes=form.cleaned_data.get("notes", ""),
            subtotal=money["subtotal"],
            shipping=money["shipping"],
            total=money["total"],
        )
        for line in lines:
            OrderItem.objects.create(
                order=order,
                product=line["product"],
                name=line["product"].name_en,
                size=line["size"],
                unit_price=line["product"].price,
                quantity=line["quantity"],
            )
        # The id only exists after the insert, so the number is filled in here.
        order.number = f"{settings.STORE_ORDER_PREFIX}-{FIRST_ORDER_NUMBER + order.id}"
        order.save(update_fields=["number"])
    return order
