from django.db import models

# ─────────────────────────────────────────────────────────────
# El MODELO todavía está vacío a propósito.
#
# Este ejemplo inicial solo recorre URL → Vista → Plantilla,
# es decir, la mitad del patrón MVC.
#
# La capa de datos (Modelo + base de datos + formularios) se ve
# en el "Ejemplo Final" (proyecto contactos_api), donde aparece:
#
#     class Contact(models.Model):
#         name = models.CharField(max_length=100)
#         ...
# ─────────────────────────────────────────────────────────────
