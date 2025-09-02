from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from clientes.models import Cliente
from mascotas.models import Mascota
from citas_medicas.models import CitaMedica
from spa_peludo.models import CitaSpa
from datetime import date, timedelta


@login_required
def home(request):
    # Estadísticas generales
    total_clientes = Cliente.objects.filter(activo=True).count()
    total_mascotas = Mascota.objects.filter(activo=True).count()

    # Citas de hoy
    hoy = date.today()
    citas_medicas_hoy = CitaMedica.objects.filter(fecha__date=hoy).count()
    citas_spa_hoy = CitaSpa.objects.filter(fecha__date=hoy).count()

    # Próximas citas (próximos 7 días)
    proximos_7_dias = hoy + timedelta(days=7)
    proximas_citas_medicas = CitaMedica.objects.filter(
        fecha__date__range=[hoy, proximos_7_dias],
        estado__in=["pendiente", "confirmada"],
    ).select_related("cliente", "mascota")[:5]

    proximas_citas_spa = CitaSpa.objects.filter(
        fecha__date__range=[hoy, proximos_7_dias],
        estado__in=["pendiente", "confirmada"],
    ).select_related("cliente", "mascota")[:5]

    context = {
        "total_clientes": total_clientes,
        "total_mascotas": total_mascotas,
        "citas_medicas_hoy": citas_medicas_hoy,
        "citas_spa_hoy": citas_spa_hoy,
        "proximas_citas_medicas": proximas_citas_medicas,
        "proximas_citas_spa": proximas_citas_spa,
    }
    return render(request, "dashboard/home.html", context)
