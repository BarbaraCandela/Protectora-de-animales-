from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .forms import CrearCuentaForm, ActualizarCuentaForm
from django.contrib.auth import get_user_model
import secrets
from .models import Perfil
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.views.decorators.http import require_POST

Usuario = get_user_model()

def generar_nombre_usuario(nombre, apellidos):
    palabras = f"{nombre} {apellidos}".split()
    iniciales = ''.join(palabra[0] for palabra in palabras).upper()
    numero = 1
    nombre_usuario = f"{iniciales}{numero}"
    while Usuario.objects.filter(username=nombre_usuario).exists():
        numero += 1
        nombre_usuario = f"{iniciales}{numero}"
    return nombre_usuario

def generar_contrasena():
    return secrets.token_urlsafe(12)  

def es_administrador(usuario):
    return usuario.is_authenticated and (
        usuario.is_superuser or ( hasattr(usuario, "perfil")
            and usuario.perfil.rol == Perfil.Rol.ADMINISTRADOR
        )
    )
def pagina_inicial(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("pagina_protegida")
        else:
            return render(request,'protectora/login.html', {"error": "Credenciales inválidas"})
    return render(request,'protectora/login.html') 

@login_required(login_url='pagina_inicial')
def pagina_protegida(request):
    puede_crear_cuenta = es_administrador(request.user)
    return render(request, "protectora/pagina_inicial.html", {"puede_crear_cuenta": puede_crear_cuenta})

@user_passes_test(es_administrador, login_url="pagina_inicial")
def crear_cuenta(request):
    if request.method == "POST":
        form = CrearCuentaForm(request.POST)
        if form.is_valid():
            datos = form.cleaned_data
            nombre_usuario = generar_nombre_usuario(
                datos["nombre"],
                datos["apellidos"]
            )
            contrasena_inicial = generar_contrasena()
            usuario = Usuario.objects.create_user(
                username=nombre_usuario,
                password=contrasena_inicial,
                first_name=datos["nombre"],
                last_name=datos["apellidos"],
            )
            Perfil.objects.create(
                usuario=usuario,
                rol=datos["rol"],
                dni=datos["dni"],
            )
            return render(request, "protectora/cuenta_creada.html", {
                "nombre": datos["nombre"],
                "apellidos": datos["apellidos"],
                "nombre_usuario": nombre_usuario,
                "contrasena_inicial": contrasena_inicial
            })
    else:
        form = CrearCuentaForm()

    return render(request, "protectora/crear_cuenta.html", {"form": form})

@user_passes_test(es_administrador, login_url="pagina_inicial")
def consultar_cuentas(request):
    perfiles = Perfil.objects.select_related("usuario").all()
    return render(request, "protectora/consultar_cuentas.html", {"perfiles": perfiles})

@user_passes_test(es_administrador, login_url="pagina_inicial")
def detalle_cuenta(request, perfil_id):
    perfil = get_object_or_404(Perfil, id=perfil_id)
    return render(request, "protectora/detalle_cuenta.html", {"perfil": perfil})

@user_passes_test(es_administrador, login_url="pagina_inicial")
def actualizar_cuenta(request, perfil_id):
    perfil = get_object_or_404(Perfil, id=perfil_id)
    if request.method == "POST":
        form = ActualizarCuentaForm(request.POST, perfil=perfil)
        if form.is_valid():
            datos = form.cleaned_data
            usuario = perfil.usuario
            usuario.first_name = datos["nombre"]
            usuario.last_name = datos["apellidos"]
            usuario.username = datos["username"]
            if datos["restablecer_contrasena"]:
                nueva_contrasena = generar_contrasena()
                usuario.set_password(nueva_contrasena)
            usuario.save()
            perfil.dni = datos["dni"]
            perfil.rol = datos["rol"]
            perfil.save()
            
            if datos["restablecer_contrasena"]:
                messages.success(request, f"Contraseña restablecida a: {nueva_contrasena}")
            return redirect("detalle_cuenta", perfil_id=perfil.id)
    else:
        form = ActualizarCuentaForm(perfil=perfil)

    return render(request, "protectora/actualizar_cuenta.html", {"form": form, "perfil": perfil})

@user_passes_test(es_administrador, login_url="pagina_inicial")
@require_POST
def dar_baja_cuenta(request, perfil_id):
    perfil = get_object_or_404(Perfil, id=perfil_id)
    usuario = perfil.usuario
    usuario.is_active = False
    usuario.save()
    messages.success(request, f"La cuenta de {usuario.username} ha sido dada de baja.")
    return redirect("detalle_cuenta", perfil_id=perfil.id)