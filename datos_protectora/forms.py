from django import forms
from .models import DatosProtectora                       

class CrearDatosProtectoraForm(forms.ModelForm):
    fecha_fundacion = forms.DateField(
    input_formats=["%d/%m/%Y"],
    widget=forms.DateInput(
        format="%d/%m/%Y",
        attrs={"placeholder": "dd/mm/aaaa"},
    )
    )
    class Meta:
        model = DatosProtectora
        fields = ['nombre', 'direccion', 'telefono', 'correo_electronico', 'fecha_fundacion']


