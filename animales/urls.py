from django.urls import path
from . import views

app_name = "animales"
urlpatterns = [
    path('registrar/', views.registrar_animal, name='registrar_animal')
]