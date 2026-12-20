from django.db import models

class Animal(models.Model):
    nombre = models.CharField(max_length=100)
    especie = models.CharField(max_length=50)
    raza = models.CharField(max_length=50, blank=True)
    edad = models.CharField(max_length=20, blank=True)
    foto = models.ImageField(upload_to='fotos_animales/', blank=True)
    fecha_ingreso = models.DateField()
    lugar = models.CharField(max_length=100, blank=True)
    estado = models.CharField(max_length=50, default='En la protectora', choices=[('En la protectora', 'En la protectora'), ('Adoptado', 'Adoptado')])
    activo = models.BooleanField(default=True)
   
    def __str__(self):
        return f"{self.nombre} - {self.especie} - {self.raza} - {self.edad} - {self.estado} - {self.lugar}"