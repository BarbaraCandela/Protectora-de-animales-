from django import forms
from .models import Animal

class AnimalForm(forms.ModelForm):
    fecha_ingreso = forms.DateField(
    input_formats=["%d/%m/%Y"],
    widget=forms.DateInput(
        format="%d/%m/%Y",
        attrs={"placeholder": "dd/mm/aaaa"},
    )
    )
    class Meta:
        model = Animal
        fields = ['nombre', 'especie', 'raza', 'edad', 'foto', 'fecha_ingreso','lugar', 'estado']
        widgets ={ "foto": forms.FileInput(attrs={"accept":"image/*"})}