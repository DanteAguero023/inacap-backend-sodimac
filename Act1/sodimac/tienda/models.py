from django.db import models


class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50)
    precio = models.IntegerField()
    imagen = models.CharField(max_length=200, blank=True)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

    @property
    def precio_formateado(self):
        return f"{self.precio:,}".replace(",", ".")


class Mensaje(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    mensaje = models.TextField()
    creado = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} <{self.email}>"
