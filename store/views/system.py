"""The two addresses the host needs: uploaded photos, and a health check."""

import mimetypes
import os

from django.conf import settings
from django.http import FileResponse, Http404, JsonResponse
from django.utils import timezone

# How long a browser may keep an uploaded photo, in seconds (one week).
MEDIA_CACHE_SECONDS = 604800


def serve_media(request, path):
    """Serve uploaded product photos out of MEDIA_ROOT.

    Keeps the shop self-contained on any host: no extra web-server rule, and the
    photos survive as long as the media folder does.
    """
    safe_path = os.path.normpath(os.path.join(settings.MEDIA_ROOT, path))
    if not safe_path.startswith(str(settings.MEDIA_ROOT)) or not os.path.isfile(safe_path):
        raise Http404("Not found")

    content_type, _ = mimetypes.guess_type(safe_path)
    response = FileResponse(
        open(safe_path, "rb"), content_type=content_type or "application/octet-stream"
    )
    response["Cache-Control"] = f"public, max-age={MEDIA_CACHE_SECONDS}"
    return response


def healthz(request):
    """A small page a host can ping to see that the app is up."""
    return JsonResponse({"ok": True, "time": timezone.now().isoformat()})
