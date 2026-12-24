from pathlib import Path

from django.http import HttpResponse, JsonResponse
from django.urls import path
from matches.views import jadval, jamoa, oyinlar, toppurarlar

SAHIFA = Path(__file__).resolve().parent.parent / "matches" / "sahifa.html"


def bosh_sahifa(request):
    return HttpResponse(SAHIFA.read_text(encoding="utf-8"))


def manifest(request):
    return JsonResponse({
        "name": "FootApp - Soccer Live Scores",
        "short_name": "FootApp",
        "start_url": "/",
        "display": "standalone",
        "background_color": "#0a1438",
        "theme_color": "#0a1438",
        "icons": [{"src": "/icon.png", "sizes": "512x512", "type": "image/png"}],
    })


def ikonka(request):
    return HttpResponse((SAHIFA.parent / "icon.png").read_bytes(), content_type="image/png")


urlpatterns = [
    path("manifest.json", manifest),
    path("icon.png", ikonka),
    path("", bosh_sahifa),
    path("api/oyinlar/", oyinlar),
    path("api/jadval/", jadval),
    path("api/toppurarlar/", toppurarlar),
    path("api/jamoa/<int:jamoa_id>/", jamoa),
]