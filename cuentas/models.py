from django.db import models
from django.conf import settings

class Perfil(models.Model):
    class Rol(models.TextChoices):
        ADMINISTRADOR = 'Administrador', 'Administrador'
        PERSONAL = 'Personal', 'Personal'
        
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name='perfil'
        )
    dni = models.CharField(max_length=9, unique=True)
    rol = models.CharField(max_length=20, choices=Rol.choices, default=Rol.PERSONAL)

    def __str__(self):
        return f"{self.usuario.username} - {self.rol}"
    
