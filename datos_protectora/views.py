from django.shortcuts import render,redirect
from .forms import CrearDatosProtectoraForm
from django.contrib.auth.decorators import user_passes_test
from cuentas.views import es_administrador
from .models import DatosProtectora
from django.contrib import messages
from django.contrib.auth.decorators import login_required



@user_passes_test(es_administrador, login_url='pagina_inicial')
def crear_datos_protectora(request):
    if request.method == 'POST' and DatosProtectora.objects.exists():
        return redirect('datos_protectora:consultar_datos_protectora')
    
    if request.method == 'POST':
            form = CrearDatosProtectoraForm(request.POST)
            if form.is_valid():
                form.save()
                return render(request, 'datos_protectora/ficha_creada.html', {
                'nombre': form.cleaned_data['nombre'],
                'correo_electronico': form.cleaned_data['correo_electronico'],
                'telefono': form.cleaned_data['telefono'],
                'direccion': form.cleaned_data['direccion'],
                'fecha_fundacion': form.cleaned_data['fecha_fundacion'],
             })

    else:
        form = CrearDatosProtectoraForm()
    
    return render(request, 'datos_protectora/crear_datos_protectora.html', {'form': form})

@login_required(login_url='pagina_inicial')
def consultar_datos_protectora(request):
    protectora = DatosProtectora.objects.first()
    return render(request, "datos_protectora/consultar_datos_protectora.html", {"protectora": protectora})

@user_passes_test(es_administrador, login_url='pagina_inicial')
def actualizar_datos_protectora(request):
    protectora = DatosProtectora.objects.first()
    if not protectora:
        return redirect('datos_protectora:crear_datos_protectora')
    if request.method == 'POST':
        form = CrearDatosProtectoraForm(request.POST, instance=protectora)
        if form.is_valid():
            form.save()
            messages.success(request, "Los datos de la protectora se han actualizado correctamente.")
            return redirect('datos_protectora:consultar_datos_protectora')
    else:
        form = CrearDatosProtectoraForm(instance=protectora)
    
    return render(request, 'datos_protectora/actualizar_datos_protectora.html', {'form': form})