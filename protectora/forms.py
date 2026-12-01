from django import forms
from .models import Perfil


class CrearCuentaForm(forms.Form):
    nombre = forms.CharField(max_length=50)
    apellidos = forms.CharField(max_length=100)
    dni = forms.CharField(max_length=9)
    rol = forms.ChoiceField(choices=Perfil.Rol.choices)
    
    def clean_dni(self):
        dni = self.cleaned_data["dni"].strip().upper()

        if Perfil.objects.filter(dni=dni).exists():
            raise forms.ValidationError("Ya existe una cuenta con ese DNI.")
        return dni