from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator

class Producto(models.Model):
    nombre = models.CharField(max_length=100,unique=True)
    existencias = models.PositiveIntegerField()
    stock_minimo = models.PositiveIntegerField()
    activo = models.BooleanField(default=True)
    
    @property
    def stock_bajo(self):
        return self.activo and self.existencias <= self.stock_minimo


    def __str__(self):
        return self.nombre

class Movimiento(models.Model):
    class TipoMovimiento(models.TextChoices):
        ENTRADA = 'Entrada', 'Entrada'
        SALIDA = 'Salida', 'Salida'

    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    tipo_movimiento = models.CharField(max_length=10, choices=TipoMovimiento.choices)
    cantidad = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    fecha = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.tipo_movimiento} - {self.producto.nombre} - {self.cantidad}"