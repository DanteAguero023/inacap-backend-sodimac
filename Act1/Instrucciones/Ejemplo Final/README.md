# Ejemplo Final – `contactos_api` · Semana 1, Clase 1

Ejemplo de referencia para la **Unidad de Aprendizaje 1 – Tecnologías del lado del servidor**.
Es una aplicación Django mínima pero **completa y funcional**: un formulario de contacto que
guarda en base de datos y lista los registros. Sirve para mostrar en vivo el patrón **MVC/MTV**,
el ciclo *request → response* y por qué un framework nos ahorra trabajo.

> Antes de este proyecto conviene revisar el **[Ejemplo Inicial](../Ejemplo%20Inicial/README.md)**,
> que muestra el recorrido URL → Vista → Plantilla sin base de datos.
> Aquí se completa el patrón agregando el **Modelo**, los formularios y el admin.

> Origen: `2025/Clases/Semana 1/Ejemplo Django/contactos_api` (copiado y actualizado para 2026).

---

## 1. Qué demuestra este ejemplo (mapa con la Clase 1)

| Concepto de la Clase 1 | Dónde se ve en el código |
|---|---|
| Lado del servidor vs lado del cliente | El navegador solo envía un POST; toda la lógica y la BD viven en el servidor |
| Protocolo HTTP (GET / POST) | `contacts/views.py` distingue `request.method` |
| Patrón MVC (en Django: **MTV**) | **M**odel → `models.py`, **T**emplate → `templates/contacts/home.html`, **V**iew → `views.py` |
| Rutas / URLs | `contactos_api/urls.py` (proyecto) → `contacts/urls.py` (app) |
| Seguridad: CSRF | `{% csrf_token %}` en el template + middleware CSRF activo |
| ORM (sin escribir SQL) | `Contact.objects.order_by("-created_at")` |
| Migraciones | `contacts/migrations/0001_initial.py` |
| Panel de administración gratis | `contacts/admin.py` + `/admin/` |

**Contraste recomendado en clase:** mostrar primero
`2025/Clases/Semana 1/Ejemplo sin framework/` (Flask + SQL a mano + fetch en JS) y después este
proyecto, para que se vea qué resuelve Django por nosotros: ORM, validación de formularios,
CSRF, admin, rutas y plantillas.

---

## 2. Cómo se interpreta el MVC en Django: el patrón MTV

Django **sí** implementa MVC, pero le cambia los nombres a dos de las tres capas, y ahí está la
confusión más común de la Clase 1: **la "vista" de Django NO es la "vista" de MVC**.

| MVC clásico | Django lo llama | Archivo en este proyecto |
|---|---|---|
| **Modelo** — datos y reglas de negocio | **Model** | `contacts/models.py` |
| **Vista** — lo que ve el usuario, la presentación | **Template** | `contacts/templates/contacts/home.html` |
| **Controlador** — recibe la petición, decide qué hacer y qué mostrar | **View** | `contacts/views.py` |
| *(parte del controlador)* — decide qué código atiende cada URL | **URLconf** | `contactos_api/urls.py`, `contacts/urls.py` |

Por eso a la arquitectura de Django se la llama **MTV: Model – Template – View**.

**El desplazamiento es solo de nombres:** lo que MVC llama *controlador*, Django lo llama *view*;
y lo que MVC llama *vista*, Django lo llama *template*.

### ¿Por qué Django lo llamó distinto?

Porque **el controlador es, en buena parte, el framework mismo**. Lo que en un MVC "puro"
tendrías que escribir tú — leer la URL, interpretar el método HTTP, decidir qué función ejecutar,
armar la respuesta — Django ya lo trae resuelto en el *URL dispatcher* y en el ciclo
request/response. Lo que uno escribe en `views.py` no es el controlador completo, sino
**la lógica de esa petición concreta**: qué pedirle al modelo y qué plantilla renderizar.

### El flujo, con este proyecto en la mano

Cuando alguien envía el formulario de contacto:

```
Navegador
   │  POST /   (name, email, message, csrf_token)
   ▼
┌─────────────┐
│   URLconf   │  contactos_api/urls.py → contacts/urls.py
│             │  "esta URL la atiende home()"        ← controlador que aporta el framework
└──────┬──────┘
       ▼
┌─────────────┐
│    VIEW     │  contacts/views.py → home(request)
│             │   1. ¿Es POST? → ContactForm(request.POST)
│ = CONTROLA- │   2. form.is_valid()  → valida
│   DOR (MVC) │   3. form.save() ──────────────┐    ← controlador que escribimos nosotros
│             │   4. redirect(...)  [PRG]      │
└──────┬──────┘                                ▼
       │                                ┌─────────────┐      ┌──────────────┐
       │  5. render(contexto)           │    MODEL    │ ───> │  db.sqlite3  │
       ▼                                │ models.py   │ <─── │ contacts_... │
┌─────────────┐                         │ = MODELO    │      └──────────────┘
│  TEMPLATE   │  home.html              └─────────────┘
│ = VISTA(MVC)│  {% for c in contacts %}
└──────┬──────┘
       ▼
   HTML de vuelta al navegador
```

En un **GET** el recorrido es el mismo pero sin los pasos 2–4: la view le pide al modelo
`Contact.objects.order_by("-created_at")`, se lo pasa al template como contexto, y el template
solo lo dibuja.

<details>
<summary>El mismo diagrama en Mermaid (se ve en la vista previa de VS Code o GitHub)</summary>

```mermaid
flowchart LR
    B["🌐 Navegador"] -->|"POST /"| U["URLconf<br/>urls.py"]
    U -->|"despacha"| V["View · home()<br/>views.py<br/><b>= Controlador MVC</b>"]
    V <-->|"valida y guarda"| F["ContactForm<br/>forms.py"]
    V <-->|"ORM"| M["Model · Contact<br/>models.py<br/><b>= Modelo MVC</b>"]
    M <--> DB[("db.sqlite3")]
    V -->|"render + contexto"| T["Template<br/>home.html<br/><b>= Vista MVC</b>"]
    T -->|"HTML"| B
```
</details>

### La regla práctica

Cada capa tiene una responsabilidad y **no debe invadir la otra**:

- El **modelo** no sabe que existe HTTP ni HTML. Solo sabe de datos.
- El **template** no consulta la base de datos ni decide nada: solo muestra lo que le llega en el
  contexto. Por eso el lenguaje de plantillas es deliberadamente limitado y no permite escribir
  Python arbitrario.
- La **view** coordina, pero no genera HTML a mano ni escribe SQL a mano.

Se puede comprobar en clase abriendo los archivos: en `home.html` no hay ni un `SELECT`,
y en `views.py` no hay ni una etiqueta `<div>`.

### Los dos malentendidos típicos

1. *"`views.py` es la vista, entonces ahí va el HTML"* → no: el HTML vive en `templates/`.
   `views.py` es el **controlador**.
2. *"entonces Django no usa MVC"* → sí lo usa, con otros nombres y con el controlador
   parcialmente automatizado. Django mismo se autodenomina "MTV" para evitar la discusión.

---

## 3. Estructura del proyecto

```
contactos_api/
├── manage.py                 # Utilidad de línea de comandos de Django
├── requirements.txt          # Dependencias (Django 5.2.5)
├── .gitignore
│
├── contactos_api/            # ⚙️ CONFIGURACIÓN del proyecto (no es la app)
│   ├── settings.py           # INSTALLED_APPS, BD, middlewares, templates
│   ├── urls.py               # Router raíz: /admin/ e include de la app
│   ├── wsgi.py / asgi.py     # Puntos de entrada para el servidor de producción
│   └── __init__.py
│
└── contacts/                 # 📦 APP "contacts" (la funcionalidad)
    ├── models.py             # Modelo Contact  → tabla en la BD
    ├── forms.py              # ContactForm (ModelForm) → validación + HTML
    ├── views.py              # Vista home(): GET muestra, POST guarda
    ├── urls.py               # Rutas de la app
    ├── admin.py              # Registro del modelo en el panel /admin/
    ├── apps.py               # Configuración de la app
    ├── tests.py              # Espacio para pruebas
    ├── migrations/
    │   └── 0001_initial.py   # Crea la tabla contacts_contact
    └── templates/contacts/
        └── home.html         # Plantilla: formulario + listado (CSS incluido)
```

> `db.sqlite3` **no** viene incluido a propósito: se crea al ejecutar `migrate`,
> así los estudiantes ven nacer la base de datos.

---

## 4. Recorrido por los archivos clave

### `contacts/models.py` — el Modelo
```python
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} <{self.email}>"
```
Cada atributo es una columna. `auto_now_add=True` guarda la fecha automáticamente al crear.
`__str__` define cómo se ve el objeto en el admin y en la shell.

### `contacts/forms.py` — el Formulario
`ContactForm` es un **ModelForm**: se construye a partir del modelo, por lo que valida solo
(por ejemplo, rechaza un email mal escrito) y genera el HTML de los campos. Los `widgets`
solo agregan los `placeholder`.

### `contacts/views.py` — la Vista (el "controlador")
```python
def home(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse("contacts:home"))   # patrón PRG
    else:
        form = ContactForm()

    contacts = Contact.objects.order_by("-created_at")
    return render(request, "contacts/home.html", {"form": form, "contacts": contacts})
```
Puntos para explicar en clase:
- **PRG (Post/Redirect/Get):** tras guardar se redirige, para que al refrescar el navegador no
  se reenvíe el formulario y se dupliquen registros.
- `form.is_valid()` centraliza la validación.
- `render()` mezcla plantilla + contexto y devuelve la respuesta HTTP.

### `contacts/urls.py` y `contactos_api/urls.py` — las Rutas
```python
# contactos_api/urls.py (proyecto)
path("admin/", admin.site.urls),
path("", include(("contacts.urls", "contacts"), namespace="contacts")),

# contacts/urls.py (app)
path("", home, name="home"),
path("home", home, name="home-alt"),
```
El proyecto delega en la app (`include`). El `namespace="contacts"` es lo que permite escribir
`reverse("contacts:home")` en la vista en vez de dejar la URL escrita a mano.

### `contacts/templates/contacts/home.html` — la Plantilla
Usa el lenguaje de plantillas de Django: `{% csrf_token %}`, `{% if %}`, `{% for %}`, `{{ variable }}`.
El CSS va embebido para que el ejemplo sea autocontenido (en semanas siguientes se pasa a `static/`).

### `contacts/admin.py` — el Admin
```python
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created_at")
    search_fields = ("name", "email", "message")
    list_filter = ("created_at",)
```
Con estas líneas se obtiene un CRUD completo en `/admin/`: buen momento para mostrar el valor
de usar un framework.

---

## 5. Cómo ejecutarlo

Requisitos: **Python 3.10 o superior** y `pip`.

```bash
# 1) Entrar a la carpeta del proyecto (la que tiene manage.py)
cd "2026/Semana 1/Ejemplo Final/contactos_api"

# 2) Crear y activar el entorno virtual
python3 -m venv .venv
source .venv/bin/activate          # Windows:  .venv\Scripts\activate

# 3) Instalar dependencias
pip install -r requirements.txt

# 4) Crear la base de datos
python manage.py migrate

# 5) Levantar el servidor de desarrollo
python manage.py runserver
```

Abrir en el navegador: **http://127.0.0.1:8000/**

Completar nombre, correo y mensaje → **Guardar**. La página se recarga y el contacto aparece
en el listado, almacenado en `db.sqlite3`.

### Panel de administración (opcional)
```bash
python manage.py createsuperuser
python manage.py runserver
```
Ingresar en **http://127.0.0.1:8000/admin/** con el usuario creado.

### Comandos útiles para la demo
```bash
python manage.py check                 # Verifica el proyecto sin levantarlo
python manage.py makemigrations        # Genera migraciones tras cambiar models.py
python manage.py showmigrations        # Estado de las migraciones
python manage.py shell                 # Consola con el ORM cargado
python manage.py runserver 8001        # Cambiar de puerto
```

Ejemplo dentro de `python manage.py shell` (útil para mostrar el ORM sin navegador):
```python
from contacts.models import Contact
Contact.objects.create(name="Ada", email="ada@test.cl", message="Hola")
Contact.objects.all()
Contact.objects.filter(email__endswith="test.cl").count()
```

---

## 6. Problemas frecuentes

| Síntoma | Causa / solución |
|---|---|
| `command not found: python` | Usar `python3` (macOS/Linux) o activar el `.venv` |
| `ModuleNotFoundError: No module named 'django'` | Falta activar el `.venv` o correr `pip install -r requirements.txt` |
| `no such table: contacts_contact` | Falta `python manage.py migrate` |
| `CSRF verification failed` | Se borró `{% csrf_token %}` del `<form>` |
| `Error: That port is already in use` | Cerrar el otro servidor o usar `python manage.py runserver 8001` |
| Página 404 en `/` | Revisar que `contacts.urls` esté incluido en `contactos_api/urls.py` |

---

## 7. Cambios respecto a la versión 2025

- La vista responde también en la **raíz** `/` (antes solo en `/home`).
- Se **registró `Contact` en el admin** con `list_display`, `search_fields` y `list_filter`.
- Se agregaron `requirements.txt` y `.gitignore`.
- Se eliminaron `db.sqlite3` y los `__pycache__` para entregar el proyecto limpio.

> ⚠️ Configuración solo para desarrollo: `DEBUG = True` y la `SECRET_KEY` está escrita en
> `settings.py`. En producción ambas cosas deben cambiarse (se ve más adelante en la asignatura).

---

## 8. Actividad sugerida (cierre de la Clase 1)

Alineada con la Actividad 1 de la presentación (*diseñar el modelado MVC de un caso particular*):

1. Dibujar el MVC de este proyecto: ¿qué archivo es el Modelo, cuál el Controlador y cuál la
   Vista? (ojo con la trampa de los nombres: ver la sección 2).
2. Seguir el recorrido de un POST desde el navegador hasta `db.sqlite3`, nombrando la capa que
   interviene en cada paso.
3. **Detectar la capa rota:** el docente coloca a propósito un `Contact.objects.filter(...)`
   dentro del template, o un `<div>` dentro de `views.py`. ¿Qué regla del patrón se violó y
   dónde debería ir ese código?
4. Agregar un campo `telefono` al modelo `Contact`, correr `makemigrations` + `migrate`,
   incluirlo en el formulario y mostrarlo en el listado. ¿Cuántas capas hubo que tocar?
