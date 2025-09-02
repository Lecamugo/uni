from django import forms
from .models import CitaMedica
from clientes.models import Cliente
from mascotas.models import Mascota


class CitaMedicaForm(forms.ModelForm):
    class Meta:
        model = CitaMedica
        fields = [
            "cliente",
            "mascota",
            "fecha",
            "tipo",
            "motivo",
            "observaciones",
            "estado",
            "costo",
        ]
        # ...widgets y labels...

    def __init__(self, *args, **kwargs):
        cliente_id = kwargs.pop('cliente_id', None)  # Extraer antes de super()
        super().__init__(*args, **kwargs)
        self.fields["cliente"].queryset = Cliente.objects.filter(activo=True).order_by(
            "nombre", "apellido"
        )
        if cliente_id:
            self.fields["mascota"].queryset = Mascota.objects.filter(cliente_id=cliente_id, activo=True).order_by("nombre")
        else:
            self.fields["mascota"].queryset = Mascota.objects.filter(activo=True).order_by("nombre")

        # Si se pasa una mascota específica por GET
        if "initial" in kwargs and "mascota" in kwargs["initial"]:
            mascota_id = kwargs["initial"]["mascota"]
            if mascota_id:
                try:
                    mascota = Mascota.objects.get(pk=mascota_id)
                    self.fields["cliente"].initial = mascota.cliente
                    self.fields["mascota"].queryset = Mascota.objects.filter(
                        cliente=mascota.cliente, activo=True
                    )
                except Mascota.DoesNotExist:
                    pass

class CitaMedicaCompletaForm(CitaMedicaForm):
    class Meta(CitaMedicaForm.Meta):
        fields = CitaMedicaForm.Meta.fields + ["diagnostico", "tratamiento"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["diagnostico"] = forms.CharField(
            widget=forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Diagnóstico médico",
                }
            ),
            label="Diagnóstico",
            required=False,
        )
        self.fields["tratamiento"] = forms.CharField(
            widget=forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Tratamiento prescrito",
                }
            ),
            label="Tratamiento",
            required=False,
        )
