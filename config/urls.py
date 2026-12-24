from pathlib import Path

from django.http import HttpResponse
from django.urls import path
from matches.views import jadval, jamoa, oyinlar, toppurarlar

SAHIFA = Path(__file__).resolve().parent.parent / "matches" / "sahifa.html"


def bosh_sahifa(request):
    return HttpResponse(SAHIFA.read_text(encoding="utf-8"))


urlpatterns = [
    path("", bosh_sahifa),
    path("api/oyinlar/", oyinlar),
    path("api/jadval/", jadval),
    path("api/toppurarlar/", toppurarlar),
    path("api/jamoa/<int:jamoa_id>/", jamoa),
]
