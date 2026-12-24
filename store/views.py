"""Views: the storefront, the cart, checkout, and order tracking."""
import mimetypes
import os
import time
from decimal import Decimal, InvalidOperation

from django.conf import settings
from django.contrib import messages
from django.db import transaction
from django.core.paginator import Paginator
from django.db.models import Count, Max, Min, Q
from django.http import FileResponse, Http404, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views.decorators.http import require_POST

from .cart import Cart
from .forms import CheckoutForm, TrackForm
from .models import Category, Order, OrderItem, Product
from .pricing import totals

HERO_SLIDES = [
    {
        "image": "store/img/hero1.jpg",
        "title_en": "Denim, Washed & Worn",
        "title_ar": "جينز بغسيل فاتح",
        "text_en": "Light-wash and rigid indigo denim, cut straight and wide. The pair that carries the whole wardrobe, made to be worn every day.",
        "text_ar": "جينز واسع بغسيل فاتح مع توب تريكو مظبوط. الطقم اللي يمشي مع كل حاجة، ومعمول للبس اليومي.",
        "cta": "shop",
        "cta_args": {},
    },
    {
        "image": "store/img/hero2.jpg",
        "title_en": "Coats & Layers",
        "title_ar": "بالطوات وطبقات",
        "text_en": "Black wool overcoats, tailored blazers and heavy knits for the cold weeks in Damietta. Cut clean, built to last more than one winter.",
        "text_ar": "بالطوات صوف سودا وبليزرات مقاسة وتريكو تقيل لأسابيع البرد في دمياط. قصة نضيفة وتعيش أكتر من شتا.",
        "cta": "shop",
        "cta_args": {"cat": "clothing"},
    },
    {
        "image": "store/img/hero3.jpg",
        "title_en": "Sneakers, Every Day",
        "title_ar": "سنيكرز كل يوم",
        "text_en": "Navy suede low tops and grey knit runners on a white sole, built for a full day on your feet. Simple, sharp, every day.",
        "text_ar": "سنيكرز شمواه كحلي وتريكو رمادي على نعل أبيض. بسيط ونضيف كل يوم.",
        "cta": "shop",
        "cta_args": {"cat": "sneakers"},
    },
]

ORIGIN_FILTERS = [
    {"code": "eg", "name_en": "Egyptian", "name_ar": "مصري"},
    {"code": "imported", "name_en": "Imported", "name_ar": "مستورد"},
]

SORTS = {
    "default": ("-is_featured", "name_en"),
    "price-asc": ("price", "name_en"),
    "price-desc": ("-price", "name_en"),
    "rating": ("-rating", "-reviews"),
    "new": ("-created_at",),
}


def home(request):
    categories = Category.objects.annotate(product_count=Count("products")).order_by("position")
    featured = Product.objects.filter(is_featured=True).select_related("category")[:8]
    if len(featured) < 8:
        extra = Product.objects.exclude(id__in=[p.id for p in featured])[: 8 - len(featured)]
        featured = list(featured) + list(extra)
    return render(
        request,
        "store/home.html",
        {"categories": categories, "featured": featured, "slides": HERO_SLIDES},
    )


def _decimal(value, fallback):
    try:
        return Decimal(value)
    except (TypeError, InvalidOperation):
        return fallback


def shop(request):
    products = Product.objects.select_related("category").all()

    selected = [c for c in request.GET.getlist("cat") if c]
    if selected:
        products = products.filter(category__slug__in=selected)

    bounds = Product.objects.aggregate(lo=Min("price"), hi=Max("price"))
    price_lo = int(bounds["lo"] or 0)
    price_hi = int(bounds["hi"] or 5000) + 1

    min_price = _decimal(request.GET.get("min"), None)
    max_price = _decimal(request.GET.get("max"), None)
    if min_price is not None:
        products = products.filter(price__gte=min_price)
    if max_price is not None:
        products = products.filter(price__lte=max_price)

    selected_origins = [o for o in request.GET.getlist("origin") if o]
    if selected_origins:
        products = products.filter(origin__in=selected_origins)

    in_stock_only = request.GET.get("stock") == "1"
    if in_stock_only:
        products = products.filter(in_stock=True)

    query = (request.GET.get("q") or "").strip()
    if query:
        products = products.filter(
            Q(name_en__icontains=query) | Q(name_ar__icontains=query) | Q(description_en__icontains=query)
        )

    sort = request.GET.get("sort", "default")
    products = products.order_by(*SORTS.get(sort, SORTS["default"]))

    total_products = Product.objects.count()
    categories = Category.objects.annotate(product_count=Count("products")).order_by("position")
    origin_counts = dict(Product.objects.values_list("origin").annotate(n=Count("id")))
    origin_filters = [{**row, "count": origin_counts.get(row["code"], 0)} for row in ORIGIN_FILTERS]

    paginator = Paginator(products, 12)
    page_obj = paginator.get_page(request.GET.get("page"))
    params = request.GET.copy()
    params.pop("page", None)
    querystring = params.urlencode()

    return render(
        request,
        "store/shop.html",
        {
            "products": page_obj.object_list,
            "page_obj": page_obj,
            "querystring": querystring,
            "categories": categories,
            "selected_categories": selected,
            "min_price": min_price,
            "max_price": max_price,
            "price_lo": price_lo,
            "price_hi": price_hi,
            "origin_filters": origin_filters,
            "selected_origins": selected_origins,
            "in_stock_only": in_stock_only,
            "sort": sort,
            "query": query,
            "total_products": total_products,
            "result_count": paginator.count,
            "active_category": categories.filter(slug=selected[0]).first() if len(selected) == 1 else None,
        },
    )


def product_detail(request, slug):
    product = get_object_or_404(Product.objects.select_related("category"), slug=slug)
    related = Product.objects.filter(category=product.category).exclude(id=product.id)[:4]
    return render(request, "store/product.html", {"product": product, "related": related})


def cart_detail(request):
    cart = Cart(request)
    lines = cart.items()
    return render(request, "store/cart.html", {"lines": lines, **totals(cart.subtotal)})


@require_POST
def cart_add(request):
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
    cart = Cart(request)
    for key in list(request.POST.keys()):
        if key.startswith("qty-"):
            line_key = key[4:]
            try:
                quantity = int(request.POST[key])
            except ValueError:
                continue
            cart.set_quantity(line_key, quantity)
    return redirect("store:cart")


@require_POST
def cart_remove(request):
    cart = Cart(request)
    cart.remove(request.POST.get("key", ""))
    return redirect("store:cart")


def checkout(request):
    cart = Cart(request)
    lines = cart.items()
    if not lines:
        messages.info(request, "Your cart is empty.")
        return redirect("store:shop")

    money = totals(cart.subtotal)
    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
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
                order.number = f"{settings.STORE_ORDER_PREFIX}-{1000 + order.id}"
                order.save(update_fields=["number"])
            cart.clear()
            request.session["last_order_id"] = order.id
            return redirect("store:order_success")
    else:
        form = CheckoutForm()

    return render(request, "store/checkout.html", {"form": form, "lines": lines, **money})


def order_success(request):
    order_id = request.session.get("last_order_id")
    if not order_id:
        return redirect("store:shop")
    order = get_object_or_404(Order.objects.prefetch_related("items"), id=order_id)
    return render(request, "store/order_success.html", {"order": order})


def _tracking_attempts(request) -> list[float]:
    attempts = request.session.get("track_attempts", [])
    window = settings.STORE_LOOKUP_WINDOW_MINUTES * 60
    cutoff = time.time() - window
    return [t for t in attempts if t > cutoff]


def track(request):
    order = None
    form = TrackForm(request.POST or None)
    blocked = False

    if request.method == "POST":
        attempts = _tracking_attempts(request)
        if len(attempts) >= settings.STORE_LOOKUP_MAX_TRIES:
            blocked = True
        elif form.is_valid():
            order = Order.objects.prefetch_related("items").filter(
                number__iexact=form.cleaned_data["number"],
                phone=form.cleaned_data["phone"],
            ).first()
            if order is None:
                attempts.append(time.time())
                request.session["track_attempts"] = attempts
                form.add_error(None, "No order matches that number and mobile number.")
            else:
                request.session["track_attempts"] = []

    return render(
        request,
        "store/track.html",
        {"form": form, "order": order, "blocked": blocked, "tries_left": max(0, settings.STORE_LOOKUP_MAX_TRIES - len(_tracking_attempts(request)))},
    )


def about(request):
    return render(request, "store/about.html", {"categories": Category.objects.order_by("position")})


def serve_media(request, path):
    """Serve uploaded product photos from MEDIA_ROOT.

    Keeps the shop self-contained on any host: no extra web-server config, and
    the images survive as long as the media folder does.
    """
    safe_path = os.path.normpath(os.path.join(settings.MEDIA_ROOT, path))
    if not safe_path.startswith(str(settings.MEDIA_ROOT)) or not os.path.isfile(safe_path):
        raise Http404("Not found")
    content_type, _ = mimetypes.guess_type(safe_path)
    response = FileResponse(open(safe_path, "rb"), content_type=content_type or "application/octet-stream")
    response["Cache-Control"] = "public, max-age=604800"
    return response


def healthz(request):
    from django.http import JsonResponse

    return JsonResponse({"ok": True, "time": timezone.now().isoformat()})
