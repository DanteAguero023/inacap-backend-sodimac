from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import MensajeForm
from .models import Producto


def home(request):
    if request.method == "POST":
        form = MensajeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse("tienda:home"))
    else:
        form = MensajeForm()

    productos = Producto.objects.filter(disponible=True)

    promo_html = "<div class='promo-banner'>2x1 en pinturas este fin de semana</div>"

    return render(
        request,
        "tienda/index.html",
        {"productos": productos, "form": form, "promo_html": promo_html},
    )
