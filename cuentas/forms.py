from django import forms
from .models import Perfil
from django.contrib.auth import get_user_model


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

class ActualizarCuentaForm(forms.Form):
    nombre = forms.CharField(max_length=20)
    apellidos = forms.CharField(max_length=50)
    username = forms.CharField(max_length=20)
    dni = forms.CharField(max_length=9)
    rol = forms.ChoiceField(choices=Perfil.Rol.choices)
    restablecer_contrasena = forms.BooleanField(required=False, label="Restablecer contraseña")

    
    def __init__(self, *args, perfil, **kwargs):
        self.perfil = perfil
        super().__init__(*args, **kwargs)
        self.fields["nombre"].initial = perfil.usuario.first_name
        self.fields["apellidos"].initial = perfil.usuario.last_name
        self.fields["username"].initial = perfil.usuario.username
        self.fields["dni"].initial = perfil.dni
        self.fields["rol"].initial = perfil.rol
        
    def clean_dni(self):
        dni = self.cleaned_data["dni"].strip().upper()
        if dni != self.perfil.dni and Perfil.objects.filter(dni=dni).exists():
            raise forms.ValidationError("Ya existe una cuenta con ese DNI.")
        return dni
    
    def clean_username(self):
        username = self.cleaned_data["username"].strip()
        if username != self.perfil.usuario.username and get_user_model().objects.filter(username=username).exists():
            raise forms.ValidationError("Ya existe una cuenta con ese nombre de usuario.")
        return username
        
        