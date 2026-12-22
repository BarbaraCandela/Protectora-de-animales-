from django.urls import path
from . import views

app_name= 'inventario'
urlpatterns = [
    path("crear/", views.crear_producto, name='crear_producto')
]
