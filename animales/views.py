from django.shortcuts import redirect, render, get_object_or_404
from animales.models import Animal
from cuentas.views import generar_contrasena
from .forms import ActualizarAnimalForm, RegistrarAnimalForm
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

@login_required(login_url='pagina_inicial')
def consultar_animales(request):
    animales = Animal.objects.all()
    return render(request, "animales/consultar_animales.html", {"animales": animales})

@login_required(login_url='pagina_inicial')
def ficha_animal(request, animal_id):
    animal = get_object_or_404(Animal, id=animal_id)
    return render(request, "animales/ficha_animal.html", {"animal": animal})

@login_required(login_url='pagina_inicial')
def actualizar_animal(request, animal_id):
    animal = get_object_or_404(Animal, id=animal_id)
    if request.method == "POST":
        form = ActualizarAnimalForm(request.POST, request.FILES, animal=animal)
        if form.is_valid():
            datos = form.cleaned_data
            animal.nombre = datos["nombre"]
            animal.especie = datos["especie"]
            animal.raza = datos["raza"]
            animal.edad = datos["edad"]
            animal.fecha_ingreso = datos["fecha_ingreso"]
            animal.lugar = datos["lugar"]
            animal.estado = datos["estado"]
            if datos["foto"]:
                animal.foto = datos["foto"]
            animal.save()
            return redirect("animales:ficha_animal", animal_id=animal.id)
            
    else:
        form = ActualizarAnimalForm(animal=animal)

    return render(request, "animales/actualizar_animal.html", {"form": form, "animal": animal})
