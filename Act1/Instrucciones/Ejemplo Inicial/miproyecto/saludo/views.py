"""
VISTAS de la app saludo.

Una vista es una función que recibe un HttpRequest y devuelve un HttpResponse.
En el patrón MVC esta capa cumple el rol de CONTROLADOR:
recibe la petición, prepara los datos y elige qué plantilla mostrar.
"""
from django.shortcuts import render


def inicio(request):
    """Página principal: pasa datos a la plantilla mediante el contexto."""
    contexto = {
        "asignatura": "Desarrollo Backend",
        "temas": [
            "Tecnologías del lado del servidor",
            "Protocolos, hosting y dominio",
            "Patrón MVC / MTV",
            "Introducción a Django",
        ],
    }
    return render(request, "saludo/inicio.html", contexto)


def saludar(request, nombre):
    """Ejemplo de ruta con parámetro: /saludo/ana/ → nombre = "ana"."""
    return render(request, "saludo/saludo.html", {"nombre": nombre})
