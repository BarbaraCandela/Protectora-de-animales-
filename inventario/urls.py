from django.urls import path
from . import views

app_name= 'inventario'
urlpatterns = [
    path("crear/", views.crear_producto, name='crear_producto'),
    path("consultar/", views.consultar_producto, name='consultar_producto'),
    path("ficha/<int:producto_id>/", views.ficha_producto, name='ficha_producto'),
    path("registrar_movimiento/", views.registrar_movimiento, name="registrar_movimiento"),
    path("actualizar/<int:producto_id>/", views.actualizar_producto, name="actualizar_producto"),
]
