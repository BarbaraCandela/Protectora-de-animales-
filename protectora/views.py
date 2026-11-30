from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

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
    return render(request, "protectora/pagina_inicial.html")
