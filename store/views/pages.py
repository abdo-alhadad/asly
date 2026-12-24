from django.shortcuts import render

from ..models import Category


def about(request):
    return render(
        request,
        "store/about.html",
        {"categories": Category.objects.order_by("position")},
    )
