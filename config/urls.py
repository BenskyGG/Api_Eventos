from django.contrib import admin
from django.urls import path
from django.http import JsonResponse
from django.urls import include, path, re_path


def no_encontrado(request, *args, **kwargs):
    """Cualquier ruta que no exista responde 404 en JSON (y no en HTML)."""
    return JsonResponse({'detail': 'No encontrado.'}, status=404)


urlpatterns = [
    path('api/v1/', include('eventos.urls')),
    re_path(r'^.*$', no_encontrado),   
]