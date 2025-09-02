from django import forms
from .models import CitaSpa, ServicioSpa
from clientes.models import Cliente
from mascotas.models import Mascota


class CitaSpaForm(forms.ModelForm):
    class Meta:
        model = CitaSpa
        fields = [
            "cliente",
            "mascota",
            "servicios",
            "fecha",
            "observaciones",
            "estado",
            "total",
        ]
        widgets = {
            "cliente": forms.Select(attrs={"class": "form-control"}),
            "mascota": forms.Select(attrs={"class": "form-control"}),
            "servicios": forms.CheckboxSelectMultiple(),
            "fecha": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"}
            ),
            "observaciones": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Observaciones especiales",
                }
            ),
            "estado": forms.Select(attrs={"class": "form-control"}),
            "total": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Total a pagar",
                    "step": "0.01",
                }
            ),
        }
        labels = {
            "cliente": "Cliente",
            "mascota": "Mascota",
            "servicios": "Servicios",
            "fecha": "Fecha y Hora",
            "observaciones": "Observaciones",
            "estado": "Estado",
            "total": "Total",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["cliente"].queryset = Cliente.objects.filter(activo=True)
        self.fields["mascota"].queryset = Mascota.objects.filter(activo=True)
        self.fields["servicios"].queryset = ServicioSpa.objects.filter(activo=True)


class ServicioSpaForm(forms.ModelForm):
    class Meta:
        model = ServicioSpa
        fields = ["nombre", "descripcion", "precio", "duracion_minutos", "activo"]
        widgets = {
            "nombre": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Nombre del servicio"}
            ),
            "descripcion": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Descripción del servicio",
                }
            ),
            "precio": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Precio",
                    "step": "0.01",
                }
            ),
            "duracion_minutos": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Duración en minutos",
                }
            ),
            "activo": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
        labels = {
            "nombre": "Nombre",
            "descripcion": "Descripción",
            "precio": "Precio",
            "duracion_minutos": "Duración (minutos)",
            "activo": "Activo",
        }
