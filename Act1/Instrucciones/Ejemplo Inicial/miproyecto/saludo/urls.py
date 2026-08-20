"""
URLs de la APP saludo.

Cada path() conecta una dirección con una función de views.py.
El name= permite referirse a la ruta sin escribirla a mano en el HTML.
"""
from django.urls import path

from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    # <str:nombre> captura un trozo de la URL y lo pasa como parámetro a la vista
    path("saludo/<str:nombre>/", views.saludar, name="saludar"),
]
