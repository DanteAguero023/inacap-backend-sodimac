# Ejemplo Inicial – `miproyecto` · Semana 1, Clase 1

Proyecto Django **creado desde cero**, con lo mínimo indispensable para entender el patrón
**MVC / MTV** y el ciclo *petición → respuesta*.

No tiene base de datos ni formularios a propósito: aquí solo se recorre
**URL → Vista → Plantilla**. La capa de datos (Modelo) se agrega en el
[Ejemplo Final](../Ejemplo%20Final/README.md).

---

## 1. Cómo se creó (para reproducirlo en vivo en clase)

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows:  .venv\Scripts\activate
pip install django

django-admin startproject miproyecto     # crea el PROYECTO
cd miproyecto
python manage.py startapp saludo         # crea la APP
```

Después se editaron cuatro cosas a mano:

1. `miproyecto/settings.py` → agregar `'saludo'` a `INSTALLED_APPS`.
2. `miproyecto/urls.py` → `include("saludo.urls")`.
3. `saludo/urls.py` → crearlo (no viene por defecto) y definir las rutas.
4. `saludo/views.py` + `saludo/templates/saludo/*.html` → la vista y las plantillas.

> **Proyecto ≠ App.** El *proyecto* es la configuración global (settings, urls, wsgi).
> La *app* es una funcionalidad concreta y reutilizable. Un proyecto puede tener muchas apps.

---

## 2. El patrón MVC en Django (MTV)

Django implementa MVC, pero **le cambia los nombres**, y eso es la principal fuente de confusión:

| MVC clásico | Django lo llama | Qué hace | Archivo aquí |
|---|---|---|---|
| **Modelo** | **Model** | Datos y reglas de negocio | `saludo/models.py` *(vacío en este ejemplo)* |
| **Vista** (lo que ve el usuario) | **Template** | Presentación, el HTML | `saludo/templates/saludo/inicio.html` |
| **Controlador** | **View** | Recibe la petición y decide qué responder | `saludo/views.py` |
| *(parte del controlador)* | **URLconf** | Decide qué vista atiende cada URL | `saludo/urls.py`, `miproyecto/urls.py` |

Por eso a la arquitectura de Django se le llama **MTV: Model – Template – View**.

**La idea clave:** lo que en MVC se llama *controlador*, en Django se llama *view*;
y lo que en MVC se llama *vista*, en Django se llama *template*.
Django justifica el cambio diciendo que **el controlador es el framework mismo**: la parte de
leer la URL, interpretar el método HTTP y armar la respuesta ya viene resuelta.

### Diagrama del flujo

```
                                    S E R V I D O R
   ┌──────────┐                ┌───────────────────────────────────────────────┐
   │          │  1. petición   │                                               │
   │ NAVEGADOR│ ──────────────>│  ┌─────────────┐                              │
   │          │   GET /        │  │   URLconf   │  urls.py                     │
   │ (cliente)│                │  │  "¿quién    │  ¿qué vista atiende esta URL?│
   │          │                │  │   atiende?" │                              │
   │          │                │  └──────┬──────┘                              │
   │          │                │         │ 2. despacha                         │
   │          │                │         ▼                                     │
   │          │                │  ┌─────────────┐   3. pide datos  ┌─────────┐ │
   │          │                │  │    VIEW     │ ───────────────> │  MODEL  │ │
   │          │                │  │ views.py    │ <─────────────── │models.py│ │
   │          │                │  │             │   4. datos       └────┬────┘ │
   │          │                │  │ = CONTROLA- │                       │      │
   │          │                │  │   DOR (MVC) │                  ┌────▼────┐ │
   │          │                │  └──────┬──────┘                  │   BD    │ │
   │          │                │         │ 5. render(contexto)     │ sqlite  │ │
   │          │                │         ▼                         └─────────┘ │
   │          │  7. respuesta  │  ┌─────────────┐                              │
   │          │ <──────────────│  │  TEMPLATE   │  inicio.html                 │
   │          │   HTML         │  │ = VISTA(MVC)│  6. arma el HTML             │
   └──────────┘                │  └─────────────┘                              │
                               └───────────────────────────────────────────────┘
```

En **este** ejemplo inicial los pasos 3 y 4 no ocurren todavía: la view inventa los datos
en un diccionario. En el Ejemplo Final sí se consulta el modelo.

<details>
<summary>El mismo diagrama en Mermaid (se ve en la vista previa de VS Code o GitHub)</summary>

```mermaid
flowchart LR
    B["🌐 Navegador<br/>(cliente)"] -->|"1 · GET /"| U["URLconf<br/>urls.py"]
    U -->|"2 · despacha"| V["View<br/>views.py<br/><b>= Controlador MVC</b>"]
    V <-->|"3-4 · datos"| M["Model<br/>models.py<br/><b>= Modelo MVC</b>"]
    M <--> DB[("Base de datos")]
    V -->|"5 · render + contexto"| T["Template<br/>inicio.html<br/><b>= Vista MVC</b>"]
    T -->|"6 · HTML"| B
```
</details>

### Cómo se ve en el código de este proyecto

```python
# saludo/urls.py  →  el enrutador dice quién atiende
path("", views.inicio, name="inicio")

# saludo/views.py →  el CONTROLADOR prepara los datos y elige la plantilla
def inicio(request):
    contexto = {"asignatura": "Desarrollo Backend", "temas": [...]}
    return render(request, "saludo/inicio.html", contexto)
```

```html
<!-- saludo/templates/saludo/inicio.html  →  la VISTA solo muestra -->
<h1>¡Hola! Bienvenidos a {{ asignatura }}</h1>
<ul>
  {% for tema in temas %}<li>{{ tema }}</li>{% endfor %}
</ul>
```

**Regla para no equivocarse:** en `views.py` no debe haber HTML,
y en el `.html` no debe haber consultas a la base de datos ni lógica de negocio.

---

## 3. Estructura del proyecto

```
miproyecto/
├── manage.py                  # Comandos: runserver, migrate, startapp...
├── requirements.txt
├── .gitignore
│
├── miproyecto/                # ⚙️ Configuración del PROYECTO
│   ├── settings.py            # INSTALLED_APPS (aquí se registró 'saludo'), BD, templates
│   ├── urls.py                # Router principal → incluye saludo.urls
│   ├── wsgi.py / asgi.py      # Entrada para el servidor de producción
│   └── __init__.py
│
└── saludo/                    # 📦 APP
    ├── urls.py                # Rutas de la app (creado a mano)
    ├── views.py               # inicio() y saludar()  ← el controlador
    ├── models.py              # Vacío: se explica en el Ejemplo Final
    ├── admin.py / apps.py / tests.py
    ├── migrations/
    └── templates/saludo/
        ├── inicio.html        # Página principal
        └── saludo.html        # Ruta con parámetro
```

---

## 4. Cómo ejecutarlo

Requisitos: **Python 3.10+** y `pip`.

```bash
# 1) Entrar a la carpeta que contiene manage.py
cd "2026/Semana 1/Ejemplo Inicial/miproyecto"

# 2) Entorno virtual
python3 -m venv .venv
source .venv/bin/activate          # Windows:  .venv\Scripts\activate

# 3) Dependencias
pip install -r requirements.txt

# 4) Base de datos interna de Django (sesiones, admin)
python manage.py migrate

# 5) Levantar el servidor
python manage.py runserver
```

Rutas disponibles:

| URL | Qué muestra | Archivo que responde |
|---|---|---|
| http://127.0.0.1:8000/ | Saludo + lista de contenidos | `views.inicio` → `inicio.html` |
| http://127.0.0.1:8000/saludo/ana/ | Saludo personalizado (ruta con parámetro) | `views.saludar` → `saludo.html` |
| http://127.0.0.1:8000/admin/ | Panel de administración | Django (requiere `createsuperuser`) |

Para detener el servidor: `Ctrl + C`.

---

## 5. Demostraciones sugeridas en clase

1. **Que el HTML lo genera el servidor:** ver el código fuente en el navegador
   (`Ctrl+U`) — no aparece ningún `{{ }}`, solo HTML ya resuelto.
2. **Cambiar un dato en `views.py`** (por ejemplo el nombre de la asignatura), refrescar
   y ver que el HTML cambió sin tocar el `.html`. Eso demuestra la separación de capas.
3. **Romper una ruta a propósito:** comentar el `path("", ...)` y mostrar la página de
   error 404 de Django, que lista las rutas que sí existen.
4. **Cambiar la URL a `/saludo/tu-nombre/`** para ver cómo el parámetro llega a la vista.

---

## 6. Problemas frecuentes

| Síntoma | Causa / solución |
|---|---|
| `ModuleNotFoundError: No module named 'django'` | Falta activar el `.venv` o `pip install -r requirements.txt` |
| `TemplateDoesNotExist: saludo/inicio.html` | La app no está en `INSTALLED_APPS`, o el template no está en `saludo/templates/saludo/` |
| `404 Not Found` en `/` | Falta `include("saludo.urls")` en `miproyecto/urls.py` |
| `Empty block tag` / `Could not parse` | Se escribieron llaves de plantilla sueltas (incluso dentro de un comentario HTML) |
| `That port is already in use` | `python manage.py runserver 8001` |
| `command not found: python` | Usar `python3` o activar el entorno virtual |

---

## 7. Siguiente paso

Pasar al **[Ejemplo Final](../Ejemplo%20Final/README.md)** (`contactos_api`), que agrega lo que
falta aquí: **Modelo**, base de datos, migraciones, formularios con validación, CSRF y el panel
de administración. Es el mismo patrón, con la capa de datos completa.
