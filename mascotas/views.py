from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Mascota
from .forms import MascotaForm


@login_required
def lista(request):
    mascotas = Mascota.objects.filter(activo=True).order_by("-fecha_registro")
    return render(request, "mascotas/lista.html", {"mascotas": mascotas})


@login_required
def crear(request):
    if request.method == "POST":
        form = MascotaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Mascota registrada exitosamente.")
            return redirect("mascotas:lista")
        else:
            messages.error(request, "Por favor, corrige los errores en el formulario.")
    else:
        form = MascotaForm()
    return render(request, "mascotas/crear.html", {"form": form})


@login_required
def detalle(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    return render(request, "mascotas/detalle.html", {"mascota": mascota})


@login_required
def editar(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    if request.method == "POST":
        form = MascotaForm(request.POST, instance=mascota)
        if form.is_valid():
            form.save()
            messages.success(request, "Mascota actualizada exitosamente.")
            return redirect("mascotas:detalle", pk=mascota.pk)
    else:
        form = MascotaForm(instance=mascota)
    return render(request, "mascotas/editar.html", {"form": form, "mascota": mascota})


@login_required
def eliminar(request, pk):
    mascota = get_object_or_404(Mascota, pk=pk)
    if request.method == "POST":
        mascota.activo = False
        mascota.save()
        messages.success(request, "Mascota eliminada exitosamente.")
        return redirect("mascotas:lista")
    return render(request, "mascotas/eliminar.html", {"mascota": mascota})
