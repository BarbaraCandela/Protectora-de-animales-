from django.shortcuts import render,redirect
from django.contrib.auth.decorators import user_passes_test
from cuentas.views import es_administrador
from .models import Producto, Movimiento
from .forms import ProductoForm, MovimientoForm, ActualizarProductoForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from django.db import transaction
from django.db.models import F
from django.contrib import messages
from django.views.decorators.http import require_POST
from cuentas.views import es_administrador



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
    
    return render(request, "inventario/crear_producto.html", {"form": form})

@login_required(login_url='pagina_inicial')
def consultar_producto(request):
    productos = Producto.objects.all()
    return render(request, "inventario/consultar_producto.html", {"productos": productos})

@login_required(login_url='pagina_inicial')
def ficha_producto(request, producto_id):
    producto= get_object_or_404(Producto, id=producto_id)
    return render(request, "inventario/ficha_producto.html",{"producto":producto, "es_administrador": es_administrador(request.user)})

@login_required(login_url='pagina_inicial')
def registrar_movimiento(request):
    if request.method == "POST":
        form = MovimientoForm(request.POST)
        
        if form.is_valid():
            producto = form.cleaned_data["producto"]
            cantidad = form.cleaned_data["cantidad"]
            tipo = form.cleaned_data["tipo_movimiento"]
            with transaction.atomic():
                productos = Producto.objects.filter(id=producto.id, activo=True)
                
                if tipo == Movimiento.TipoMovimiento.ENTRADA:
                    actualizados = productos.update(existencias=F("existencias") + cantidad)
                
                else:
                    actualizados = productos.filter( existencias__gte= cantidad).update(
                        existencias=F("existencias") - cantidad)
                
                if actualizados:
                    Movimiento.objects.create(producto=producto,
                    tipo_movimiento=tipo,
                    cantidad=cantidad, usuario=request.user,)
                    
            if actualizados:
                messages.success(request, "Movimiento registrado correctamente.")
                return redirect("inventario:consultar_producto")
            form.add_error( None, "Las existencias son insuficientes.")
    else:
        form = MovimientoForm()
            
    return render(request, "inventario/registrar_movimiento.html",{"form":form})

@user_passes_test(es_administrador, login_url='pagina_inicial')
def actualizar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == "POST":
        form = ActualizarProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            return redirect("inventario:ficha_producto", producto_id=producto.id)
    else:
        form = ActualizarProductoForm(instance=producto)

    return render(request, "inventario/actualizar_producto.html", {"form": form, "producto": producto})


@user_passes_test(es_administrador, login_url='pagina_inicial')
@require_POST
def dar_baja_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    producto.activo = False
    producto.save()
    messages.success(request, f"La ficha del producto {producto.nombre} ha sido dada de baja.")
    return redirect("inventario:consultar_producto")

@user_passes_test(es_administrador, login_url='pagina_inicial')
def dar_alta_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    producto.activo = True
    producto.save()
    messages.success(request, f"La ficha del producto {producto.nombre} ha sido dada de alta.")
    return redirect("inventario:ficha_producto", producto_id=producto.id)
