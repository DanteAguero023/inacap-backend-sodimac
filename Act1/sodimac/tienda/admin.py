from django.contrib import admin

from .models import Mensaje, Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "categoria", "precio", "disponible")
    search_fields = ("nombre", "categoria")
    list_filter = ("categoria", "disponible")


@admin.register(Mensaje)
class MensajeAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "creado")
    search_fields = ("nombre", "email", "mensaje")
    list_filter = ("creado",)
