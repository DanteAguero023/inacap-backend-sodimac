# Instructivo de presentación — Proyecto Sodimac (Django)

Guía para presentar la Actividad 1 (Semana 1, Clase 1): réplica simplificada de la
página de Sodimac, construida con Django siguiendo el patrón **MTV**.

---

## 1. Estructura del proyecto

Ubicación: `Act1/sodimac/`

```
sodimac/
├── manage.py
├── venv/                          # entorno virtual (no se entrega/versiona)
├── db.sqlite3                     # base de datos (se genera con migrate)
│
├── sodimac/                       # configuración del PROYECTO
│   ├── settings.py                # INSTALLED_APPS, BD, templates
│   └── urls.py                    # router raíz: /admin/ + include de "tienda"
│
└── tienda/                        # APP con toda la funcionalidad
    ├── models.py                  # Producto, Mensaje
    ├── forms.py                   # MensajeForm (ModelForm)
    ├── views.py                   # home(): GET muestra, POST guarda el contacto
    ├── urls.py                    # rutas de la app
    ├── admin.py                   # Producto y Mensaje registrados en /admin/
    ├── migrations/                # historial de cambios al modelo
    ├── templates/tienda/
    │   └── index.html             # plantilla: banner, productos, formulario
    └── static/tienda/
        ├── css/styles.css
        └── js/main.js              # carrusel, menú móvil, contador de carrito
```

---

## 2. Cómo ejecutar el proyecto antes de presentar

```bash
cd Act1/sodimac
source venv/Scripts/activate        # Windows
python manage.py migrate            # solo la primera vez o tras cambios de modelo
python manage.py runserver
```

Abrir en el navegador: **http://127.0.0.1:8000/**

Panel de administración: **http://127.0.0.1:8000/admin/**
(requiere `python manage.py createsuperuser` si aún no existe una cuenta).

---

## 3. Qué mostrar durante la presentación

1. **El sitio funcionando**: recorrer la página (header, categorías, banner,
   productos, formulario de contacto, footer).

2. **El patrón MTV en el código**, explicando la equivalencia con MVC:

   | MVC clásico | Django | Archivo |
   |---|---|---|
   | Modelo | Model | `tienda/models.py` |
   | Vista (lo que ve el usuario) | Template | `tienda/templates/tienda/index.html` |
   | Controlador | View | `tienda/views.py` |
   | — | URLconf | `sodimac/urls.py`, `tienda/urls.py` |

3. **El modelo y el ORM**: mostrar `Producto` en `models.py` y cómo `views.py`
   lo consulta con `Producto.objects.filter(disponible=True)` en vez de tener
   los productos escritos a mano en el HTML o el JavaScript.

4. **Las migraciones**: `python manage.py showmigrations tienda` para mostrar
   el historial (`0001_initial`, `0002_mensaje`).

5. **El formulario con CSRF y el patrón PRG**: completar el formulario de
   contacto, mostrar el `{% csrf_token %}` en el template y explicar que tras
   guardar se hace `redirect()` (Post/Redirect/Get) para que no se duplique el
   envío al refrescar.

6. **El panel de administración**: entrar a `/admin/` y mostrar que `Producto`
   y `Mensaje` se pueden gestionar sin tocar código ni el shell.

7. **Ejercicio de la capa rota**: mencionar que se introdujo a propósito una
   línea que viola el patrón (una `View` generando HTML a mano en vez de
   dejárselo al `Template`), explicar dónde está y cómo se corrige.

---

## 4. Checklist antes de entregar

- [ ] `python manage.py check` no marca errores.
- [ ] `python manage.py migrate` aplicado (no quedan migraciones pendientes).
- [ ] El servidor levanta con `runserver` sin errores en la consola.
- [ ] El formulario de contacto guarda correctamente (probado al menos una vez).
- [ ] `/admin/` accesible con un superusuario creado.
- [ ] `venv/` y `db.sqlite3` fuera del control de versiones si se sube a un
      repositorio (agregar `.gitignore`).
