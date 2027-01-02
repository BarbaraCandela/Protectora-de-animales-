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
        fields = ['producto', 'tipo_movimiento', 'cantidad']
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs) 
        self.fields["producto"].queryset = Producto.objects.filter(activo=True)
        
class ActualizarProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'stock_minimo']