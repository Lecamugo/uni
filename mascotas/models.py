from django.db import models
from clientes.models import Cliente


class Mascota(models.Model):
    ESPECIES = [
        ("perro", "Perro"),
        ("gato", "Gato"),
        ("conejo", "Conejo"),
        ("hamster", "Hámster"),
        ("ave", "Ave"),
        ("otro", "Otro"),
    ]

    SEXOS = [
        ("macho", "Macho"),
        ("hembra", "Hembra"),
    ]

    cliente = models.ForeignKey(
        Cliente, on_delete=models.CASCADE, related_name="mascotas"
    )
    nombre = models.CharField(max_length=100)
    especie = models.CharField(max_length=20, choices=ESPECIES)
    raza = models.CharField(max_length=100)
    sexo = models.CharField(max_length=10, choices=SEXOS)
    fecha_nacimiento = models.DateField()
    peso = models.DecimalField(max_digits=5, decimal_places=2)
    color = models.CharField(max_length=50)
    microchip = models.CharField(max_length=50, blank=True, null=True)
    observaciones = models.TextField(blank=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Mascota"
        verbose_name_plural = "Mascotas"

    def __str__(self):
        return f"{self.nombre} - {self.cliente.nombre_completo}"

    @property
    def edad_anos(self):
        from datetime import date

        today = date.today()
        return (
            today.year
            - self.fecha_nacimiento.year
            - (
                (today.month, today.day)
                < (self.fecha_nacimiento.month, self.fecha_nacimiento.day)
            )
        )
