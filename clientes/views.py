from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Cliente
from .forms import ClienteForm


@login_required
def lista(request):
    clientes = Cliente.objects.filter(activo=True).order_by("-fecha_registro")
    return render(request, "clientes/lista.html", {"clientes": clientes})


@login_required
def crear(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Cliente registrado exitosamente.")
            return redirect("clientes:lista")
    else:
        form = ClienteForm()
    return render(request, "clientes/crear.html", {"form": form})


@login_required
def detalle(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    return render(request, "clientes/detalle.html", {"cliente": cliente})


@login_required
def editar(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == "POST":
        form = ClienteForm(request.POST, instance=cliente)
        if form.is_valid():
            form.save()
            messages.success(request, "Cliente actualizado exitosamente.")
            return redirect("clientes:detalle", pk=cliente.pk)
    else:
        form = ClienteForm(instance=cliente)
    return render(request, "clientes/editar.html", {"form": form, "cliente": cliente})


@login_required
def eliminar(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == "POST":
        cliente.activo = False
        cliente.save()
        messages.success(request, "Cliente eliminado exitosamente.")
        return redirect("clientes:lista")
    return render(request, "clientes/eliminar.html", {"cliente": cliente})
