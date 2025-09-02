from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import CitaMedica
from .forms import CitaMedicaForm, CitaMedicaCompletaForm
from mascotas.models import Mascota


@login_required
def lista(request):
    cliente_id = request.GET.get("cliente")
    citas = CitaMedica.objects.all().order_by("-fecha")
    if cliente_id:
        citas = citas.filter(cliente__id=cliente_id)
    return render(request, "citas_medicas/lista.html", {"citas": citas})


@login_required
def crear(request):
    cliente_id = request.GET.get("cliente")
    if request.method == "POST":
        form = CitaMedicaForm(request.POST, cliente_id=cliente_id)
        if form.is_valid():
            form.save()
            messages.success(request, "Cita médica creada exitosamente.")
            return redirect("citas_medicas:lista")
        else:
            messages.error(request, "Por favor, corrige los errores en el formulario.")
    else:
        form = CitaMedicaForm(cliente_id=cliente_id)
    return render(request, "citas_medicas/crear.html", {"form": form})


@login_required
def detalle(request, pk):
    cita = get_object_or_404(CitaMedica, pk=pk)
    return render(request, "citas_medicas/detalle.html", {"cita": cita})


@login_required
def editar(request, pk):
    cita = get_object_or_404(CitaMedica, pk=pk)
    form_class = (
        CitaMedicaCompletaForm
        if cita.estado in ["completada", "en_proceso"]
        else CitaMedicaForm
    )

    if request.method == "POST":
        form = form_class(request.POST, instance=cita)
        if form.is_valid():
            form.save()
            messages.success(request, "Cita médica actualizada exitosamente.")
            return redirect("citas_medicas:detalle", pk=cita.pk)
    else:
        form = form_class(instance=cita)
    return render(request, "citas_medicas/editar.html", {"form": form, "cita": cita})


@login_required
def eliminar(request, pk):
    cita = get_object_or_404(CitaMedica, pk=pk)
    if request.method == "POST":
        cita.delete()
        messages.success(request, "Cita médica eliminada exitosamente.")
        return redirect("citas_medicas:lista")
    return render(request, "citas_medicas/eliminar.html", {"cita": cita})


@login_required
def completar(request, pk):
    cita = get_object_or_404(CitaMedica, pk=pk)
    if request.method == "POST":
        form = CitaMedicaCompletaForm(request.POST, instance=cita)
        if form.is_valid():
            cita_actualizada = form.save(commit=False)
            cita_actualizada.estado = "completada"
            cita_actualizada.save()
            messages.success(request, "Cita médica completada exitosamente.")
            return redirect("citas_medicas:detalle", pk=cita.pk)
    else:
        form = CitaMedicaCompletaForm(instance=cita)
    return render(request, "citas_medicas/completar.html", {"form": form, "cita": cita})
