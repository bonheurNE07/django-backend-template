from django.db import connections
from django.http import JsonResponse


def health_check(request):
    try:
        connections["default"].cursor()
        return JsonResponse({"status": "ok"})
    except Exception:
        return JsonResponse({"status": "error"}, status=500)
