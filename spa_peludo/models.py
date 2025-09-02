from django.db import models
from clientes.models import Cliente
from mascotas.models import Mascota


class ServicioSpa(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=8, decimal_places=2)
    duracion_minutos = models.IntegerField()
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Servicio Spa"
        verbose_name_plural = "Servicios Spa"

    def __str__(self):
        return self.nombre


class CitaSpa(models.Model):
    ESTADOS = [
        ("pendiente", "Pendiente"),
        ("confirmada", "Confirmada"),
        ("en_proceso", "En Proceso"),
        ("completada", "Completada"),
        ("cancelada", "Cancelada"),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE)
    servicios = models.ManyToManyField(ServicioSpa)
    fecha = models.DateTimeField()
    observaciones = models.TextField(blank=True)
    estado = models.CharField(max_length=15, choices=ESTADOS, default="pendiente")
    total = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Cita Spa"
        verbose_name_plural = "Citas Spa"
        ordering = ["-fecha"]

    def __str__(self):
        return f"Spa - {self.mascota.nombre} - {self.fecha.strftime('%d/%m/%Y %H:%M')}"

    def calcular_total(self):
        return sum(servicio.precio for servicio in self.servicios.all())
