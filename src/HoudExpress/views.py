
from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import GuiaForm
from .models import guias

# Create your views here.

def home(request):
    form = GuiaForm()
    if request.method == "POST":
        form = GuiaForm(request.POST)
        if form.is_valid():
            form.save()
            form = GuiaForm() 
            return redirect("home")  # Limpiar el formulario después de guardar

        
    activas = guias.objects.filter(estado_inicial="PE").count()
    en_transito = guias.objects.filter(estado_inicial="ET").count()
    entregadas = guias.objects.filter(estado_inicial="EN").count()
    total = guias.objects.all()[:10]
    return render(request, "houdExpress/home.html", {
        "form": form,
        "activas": activas,
        "en_transito": en_transito,
        "entregadas": entregadas,
        "total": total,
        "is_home": True
    })

def delete_guia(request, guia_id):
    if request.method == "POST":
        guia = guias.objects.get(id=guia_id)
        guia.delete()
        messages.success(request, "Guía eliminada correctamente.")
        return redirect("home")
    
    return render(request, "houdExpress/confirm_delete.html", {"guia_id": guia_id})

def edit_guia(request, guia_id):
    guia = guias.objects.get(id=guia_id)
    form = GuiaForm(instance=guia)
    
    if request.method == "POST":
        form = GuiaForm(request.POST, instance=guia)
        if form.is_valid():
            form.save()
            messages.success(request, "Guía actualizada correctamente.")
            return redirect("home")
    
    return render(request, "houdExpress/edit_guia.html", {"form": form, "guia_id": guia_id})

def guia_historial(request, guia_id):
    guia = guias.objects.get(id=guia_id)
    historial = guia.historial.all().order_by("-fecha_cambio")
    return render(request, "houdExpress/guia_historial.html", {"historial": historial, "guia": guia})
