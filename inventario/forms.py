from django import forms
from .models import Producto, Movimiento

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'existencias', 'stock_minimo']
        labels = {'existencias': 'Unidades iniciales'}

class MovimientoForm(forms.ModelForm):
    class Meta:
        model = Movimiento
        fields = ['producto', 'cantidad']