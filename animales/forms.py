from django import forms
from .models import Animal

class RegistrarAnimalForm(forms.ModelForm):
    fecha_ingreso = forms.DateField(
    input_formats=["%d/%m/%Y"],
    widget=forms.DateInput(
        format="%d/%m/%Y",
        attrs={"placeholder": "dd/mm/aaaa"},
    )
    )
    class Meta:
        model = Animal
        fields = ['nombre', 'especie', 'raza', 'edad', 'foto', 'fecha_ingreso','lugar']


class ActualizarAnimalForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    especie = forms.CharField(max_length=50)
    raza = forms.CharField(max_length=50,required=False)
    edad = forms.CharField(max_length=20,required=False)
    fecha_ingreso = forms.DateField(
        input_formats=["%d/%m/%Y"],
        widget=forms.DateInput(
            format="%d/%m/%Y",
            attrs={"placeholder": "dd/mm/aaaa"},
        )
    )
    foto = forms.ImageField(required=False)
    lugar = forms.CharField(max_length=100,required=False)
    estado = forms.ChoiceField(choices=[('En la protectora', 'En la protectora'), ('Adoptado', 'Adoptado'), ])
    
    def __init__(self, *args, animal, **kwargs):
        self.animal = animal
        super().__init__(*args, **kwargs)
        self.fields["nombre"].initial = animal.nombre
        self.fields["especie"].initial = animal.especie
        self.fields["raza"].initial = animal.raza
        self.fields["edad"].initial = animal.edad
        self.fields["fecha_ingreso"].initial = animal.fecha_ingreso
        self.fields["lugar"].initial = animal.lugar
        self.fields["estado"].initial = animal.estado