"""Root URLs: the storefront, the admin, uploaded photos, health check."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path, re_path

from store import views as store_views

admin.site.site_header = f"{settings.STORE_NAME} — store admin"
admin.site.site_title = f"{settings.STORE_NAME} admin"
admin.site.index_title = "Catalogue, orders and stock"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz/", store_views.healthz, name="healthz"),
    re_path(r"^media/(?P<path>.+)$", store_views.serve_media, name="media"),
    path("", include("store.urls", namespace="store")),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
