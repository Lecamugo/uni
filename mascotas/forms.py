from django import forms
from .models import Mascota
from clientes.models import Cliente


class MascotaForm(forms.ModelForm):
    class Meta:
        model = Mascota
        fields = [
            "cliente",
            "nombre",
            "especie",
            "raza",
            "sexo",
            "fecha_nacimiento",
            "peso",
            "color",
            "microchip",
            "observaciones",
        ]
        widgets = {
            "cliente": forms.Select(attrs={"class": "form-control"}),
            "nombre": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Nombre de la mascota"}
            ),
            "especie": forms.Select(attrs={"class": "form-control"}),
            "raza": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Raza"}
            ),
            "sexo": forms.Select(attrs={"class": "form-control"}),
            "fecha_nacimiento": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "peso": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Peso en kg",
                    "step": "0.01",
                }
            ),
            "color": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Color"}
            ),
            "microchip": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Número de microchip (opcional)",
                }
            ),
            "observaciones": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Observaciones adicionales",
                }
            ),
        }
        labels = {
            "cliente": "Cliente",
            "nombre": "Nombre",
            "especie": "Especie",
            "raza": "Raza",
            "sexo": "Sexo",
            "fecha_nacimiento": "Fecha de Nacimiento",
            "peso": "Peso (kg)",
            "color": "Color",
            "microchip": "Microchip",
            "observaciones": "Observaciones",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["cliente"].queryset = Cliente.objects.filter(activo=True).order_by(
            "nombre", "apellido"
        )
