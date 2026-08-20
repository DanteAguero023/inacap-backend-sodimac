# contacts/urls.py
from django.urls import path
from .views import home

urlpatterns = [
    # La misma vista responde en "/" y en "/home"
    path("", home, name="home"),
    path("home", home, name="home-alt"),
]
