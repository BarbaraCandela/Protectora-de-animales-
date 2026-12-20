from django.urls import path
from . import views

app_name = "animales"
urlpatterns = [
    path('registrar/', views.registrar_animal, name='registrar_animal'),
    path('consultar/', views.consultar_animales, name='consultar_animales'),
    path('ficha/<int:animal_id>/', views.ficha_animal, name='ficha_animal'),
    path('actualizar/<int:animal_id>/', views.actualizar_animal, name='actualizar_animal'),
    path('dar_baja/<int:animal_id>/', views.dar_baja_ficha, name='dar_baja_ficha'), 
]