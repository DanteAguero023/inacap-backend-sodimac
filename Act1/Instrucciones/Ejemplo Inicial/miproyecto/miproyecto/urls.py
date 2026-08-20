"""
URLs del PROYECTO (router principal).

Django entra siempre por este archivo. Aquí no se escribe lógica:
solo se decide qué app atiende cada parte de la URL.
"""
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # Todo lo que llegue a la raíz "/" lo atiende la app saludo
    path("", include("saludo.urls")),
]
