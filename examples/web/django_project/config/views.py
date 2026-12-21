"""HTTP views for the Django learning project."""

from django.http import JsonResponse


def health(request):
    return JsonResponse({"status": "ok"})
