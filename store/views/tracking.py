"""Order tracking: the order number plus the mobile number it was placed with.

Both are needed, so a guessed order number alone never shows someone else's
address, and wrong guesses are capped per session.
"""

import time

from django.conf import settings
from django.shortcuts import render

from ..forms import TrackForm
from ..models import Order

TRACK_ATTEMPTS_SESSION_KEY = "track_attempts"


def track(request):
    """The tracking form, and the order it finds."""
    form = TrackForm(request.POST or None)
    order = None
    blocked = False

    if request.method == "POST":
        attempts = _recent_attempts(request)
        if len(attempts) >= settings.STORE_LOOKUP_MAX_TRIES:
            blocked = True
        elif form.is_valid():
            order = _find_order(form.cleaned_data["number"], form.cleaned_data["phone"])
            if order is None:
                attempts.append(time.time())
                request.session[TRACK_ATTEMPTS_SESSION_KEY] = attempts
                form.add_error(None, "No order matches that number and mobile number.")
            else:
                request.session[TRACK_ATTEMPTS_SESSION_KEY] = []

    return render(
        request,
        "store/track.html",
        {
            "form": form,
            "order": order,
            "blocked": blocked,
            "tries_left": max(0, settings.STORE_LOOKUP_MAX_TRIES - len(_recent_attempts(request))),
        },
    )


def _find_order(number: str, phone: str) -> Order | None:
    """The order that has both that number and that phone number, or None."""
    return (
        Order.objects.prefetch_related("items").filter(number__iexact=number, phone=phone).first()
    )


def _recent_attempts(request) -> list[float]:
    """The failed guesses still inside the rate-limit window."""
    window_seconds = settings.STORE_LOOKUP_WINDOW_MINUTES * 60
    cutoff = time.time() - window_seconds
    return [
        attempt
        for attempt in request.session.get(TRACK_ATTEMPTS_SESSION_KEY, [])
        if attempt > cutoff
    ]
