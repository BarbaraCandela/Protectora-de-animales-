from django.shortcuts import render,redirect
from django.contrib.auth.decorators import user_passes_test
from cuentas.views import es_administrador
from .models import Producto, Movimiento
from .forms import ProductoForm, MovimientoForm

@user_passes_test(es_administrador, login_url="pagina_inicial")
def crear_producto(request):
    if request.method == "POST":
        form = ProductoForm(request.POST)
        if form.is_valid():
            producto = form.save()
            if producto.existencias > 0: Movimiento.objects.create(
                producto = producto,
                tipo_movimiento = Movimiento.TipoMovimiento.ENTRADA,
                cantidad = producto.existencias,
                usuario = request.user,
            )
            return redirect("inventario:crear_producto")
    else:
        form = ProductoForm()
    
    return render(request, "protectora/crear_producto.html", {"form": form})
