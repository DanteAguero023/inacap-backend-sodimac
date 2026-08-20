# contacts/views.py
from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import ContactForm
from .models import Contact

def home(request):
    # PRG: si es POST, valida, guarda y redirige para evitar reenvíos
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse("contacts:home"))
    else:
        form = ContactForm()

    # lista de contactos (más recientes primero)
    contacts = Contact.objects.order_by("-created_at")
    return render(request, "contacts/home.html", {"form": form, "contacts": contacts})
