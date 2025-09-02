from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import CitaSpa, ServicioSpa
from .forms import CitaSpaForm, ServicioSpaForm


@login_required
def lista(request):
    citas = CitaSpa.objects.all().order_by("-fecha")
    return render(request, "spa_peludo/lista.html", {"citas": citas})


@login_required
def crear(request):
    if request.method == "POST":
        form = CitaSpaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Cita spa creada exitosamente.")
            return redirect("spa_peludo:lista")
        else:
            messages.error(request, "Por favor, corrige los errores en el formulario.")
    else:
        form = CitaSpaForm()
    return render(request, "spa_peludo/crear.html", {"form": form})


@login_required
def detalle(request, pk):
    cita = get_object_or_404(CitaSpa, pk=pk)
    return render(request, "spa_peludo/detalle.html", {"cita": cita})


@login_required
def editar(request, pk):
    cita = get_object_or_404(CitaSpa, pk=pk)
    if request.method == "POST":
        form = CitaSpaForm(request.POST, instance=cita)
        if form.is_valid():
            form.save()
            messages.success(request, "Cita spa actualizada exitosamente.")
            return redirect("spa_peludo:detalle", pk=cita.pk)
        else:
            messages.error(request, "Por favor, corrige los errores en el formulario.")
    else:
        form = CitaSpaForm(instance=cita)
    return render(request, "spa_peludo/editar.html", {"form": form, "cita": cita})


@login_required
def eliminar(request, pk):
    cita = get_object_or_404(CitaSpa, pk=pk)
    if request.method == "POST":
        cita.delete()
        messages.success(request, "Cita spa eliminada exitosamente.")
        return redirect("spa_peludo:lista")
    return render(request, "spa_peludo/eliminar.html", {"cita": cita})
