from django.urls import path
from . import views

app_name = "datos_protectora"

urlpatterns = [
    path("crear_datos_protectora/", views.crear_datos_protectora, name="crear_datos_protectora"),
    path("consultar_datos_protectora/", views.consultar_datos_protectora, name="consultar_datos_protectora"),
    path("actualizar_datos_protectora/", views.actualizar_datos_protectora, name="actualizar_datos_protectora"),

]   
