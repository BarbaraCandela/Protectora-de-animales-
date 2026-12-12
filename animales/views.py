from django.shortcuts import render
from .forms import RegistrarAnimalForm
from django.contrib.auth.decorators import login_required

@login_required(login_url='pagina_inicial')
def registrar_animal(request):
    if request.method == "POST":
        form = RegistrarAnimalForm(request.POST, request.FILES)
        if form.is_valid():
            animal = form.save()
            return render(request, "animales/animal_registrado.html", {"animal": animal})
    else:
        form = RegistrarAnimalForm()

    return render(request, "animales/registrar_animal.html", {"form": form})
