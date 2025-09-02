from django.db import models
from clientes.models import Cliente
from mascotas.models import Mascota


class CitaMedica(models.Model):
    ESTADOS = [
        ("pendiente", "Pendiente"),
        ("confirmada", "Confirmada"),
        ("en_proceso", "En Proceso"),
        ("completada", "Completada"),
        ("cancelada", "Cancelada"),
    ]

    TIPOS = [
        ("consulta", "Consulta General"),
        ("vacunacion", "Vacunación"),
        ("cirugia", "Cirugía"),
        ("emergencia", "Emergencia"),
        ("control", "Control Post-operatorio"),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE)
    fecha = models.DateTimeField()
    tipo = models.CharField(max_length=20, choices=TIPOS)
    motivo = models.TextField()
    observaciones = models.TextField(blank=True)
    diagnostico = models.TextField(blank=True)
    tratamiento = models.TextField(blank=True)
    estado = models.CharField(max_length=15, choices=ESTADOS, default="pendiente")
    costo = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Cita Médica"
        verbose_name_plural = "Citas Médicas"
        ordering = ["-fecha"]

    def __str__(self):
        return f"Cita {self.tipo} - {self.mascota.nombre} - {self.fecha.strftime('%d/%m/%Y %H:%M')}"
