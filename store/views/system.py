import mimetypes
import os

from django.conf import settings
from django.http import FileResponse, Http404, JsonResponse
from django.utils import timezone

# How long a browser may cache an uploaded photo: one week.
MEDIA_CACHE_SECONDS = 604800


def serve_media(request, path):
    """Serve uploads ourselves, so no web-server rule is needed."""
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
    return JsonResponse({"ok": True, "time": timezone.now().isoformat()})
