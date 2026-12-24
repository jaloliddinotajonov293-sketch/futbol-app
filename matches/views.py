import os
from datetime import date, timedelta

import requests
from django.core.cache import cache
from django.http import JsonResponse

LIGALAR = ["CL", "PL", "PD", "SA", "BL1", "FL1"]


def sorov(yol, params=None):
    javob = requests.get(
        "https://api.football-data.org/v4/" + yol,
        headers={"X-Auth-Token": os.environ["FOOTBALL_TOKEN"]},
        params=params,
        timeout=10,
    )
    javob.raise_for_status()
    return javob.json()


def xato(matn, kod):
    return JsonResponse({"xato": matn}, status=kod)


def oyinlar(request):
    try:
        kun = date.fromisoformat(request.GET.get("sana", date.today().isoformat()))
    except ValueError:
        return xato("Sana formati: YYYY-MM-DD", 400)

    natija = cache.get(f"oyinlar:{kun}")
    if natija is None:
        try:
            data = sorov("matches", {"dateFrom": kun, "dateTo": kun + timedelta(days=1)})
        except requests.RequestException:
            return xato("Ma'lumot olinmadi", 502)
        natija = [
            {
                "liga": m["competition"]["name"],
                "vaqt": m["utcDate"],
                "holat": m["status"],
                "uy": m["homeTeam"]["name"],
                "uy_id": m["homeTeam"]["id"],
                "uy_logo": m["homeTeam"].get("crest"),
                "mehmon_id": m["awayTeam"]["id"],
                "mehmon_logo": m["awayTeam"].get("crest"),
                "mehmon": m["awayTeam"]["name"],
                "uy_gol": m["score"]["fullTime"]["home"],
                "mehmon_gol": m["score"]["fullTime"]["away"],
            }
            for m in data["matches"]
        ]
        cache.set(f"oyinlar:{kun}", natija, 60)

    return JsonResponse({"oyinlar": natija})


def jadval(request):
    liga = request.GET.get("liga", "PL")
    if liga not in LIGALAR:
        return xato("Bunday liga yo'q", 400)

    natija = cache.get(f"jadval:{liga}")
    if natija is None:
        try:
            data = sorov(f"competitions/{liga}/standings")
        except requests.RequestException:
            return xato("Ma'lumot olinmadi", 502)
        natija = {
            "jadval": data["standings"][0]["table"],
            "logo": data["competition"].get("emblem"),
        }
        cache.set(f"jadval:{liga}", natija, 300)

    return JsonResponse(natija)


def toppurarlar(request):
    liga = request.GET.get("liga", "PL")
    if liga not in LIGALAR:
        return xato("Bunday liga yo'q", 400)

    natija = cache.get(f"toppurarlar:{liga}")
    if natija is None:
        try:
            data = sorov(f"competitions/{liga}/scorers", {"limit": 10})
        except requests.RequestException:
            return xato("Ma'lumot olinmadi", 502)
        natija = [
            {
                "ism": s["player"]["name"],
                "jamoa": s["team"]["name"],
                "gol": s["goals"],
                "pas": s.get("assists") or 0,
            }
            for s in data["scorers"]
        ]
        cache.set(f"toppurarlar:{liga}", natija, 300)

    return JsonResponse({"toppurarlar": natija})


def jamoa(request, jamoa_id):
    natija = cache.get(f"jamoa:{jamoa_id}")
    if natija is None:
        try:
            data = sorov(f"teams/{jamoa_id}")
        except requests.RequestException:
            return xato("Ma'lumot olinmadi, bir daqiqadan keyin urinib ko'ring", 502)
        natija = {"nomi": data["name"], "futbolchilar": data.get("squad", [])}
        cache.set(f"jamoa:{jamoa_id}", natija, 3600)

    return JsonResponse(natija)