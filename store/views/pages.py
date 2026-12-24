"""The pages that are not part of buying: about, shipping, returns, contact."""

from django.shortcuts import render

from ..models import Category


def about(request):
    """About the shop, with the shipping, returns and size information."""
    return render(
        request,
        "store/about.html",
        {"categories": Category.objects.order_by("position")},
    )
