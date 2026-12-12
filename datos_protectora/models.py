from django.db import models

class DatosProtectora(models.Model):
  
    nombre = models.CharField(max_length=50)
    direccion = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    correo_electronico = models.EmailField(max_length=100)
    fecha_fundacion = models.DateField()

    def __str__(self):
        return f"{self.nombre} - {self.direccion} - {self.telefono} - {self.correo_electronico} - {self.fecha_fundacion}"