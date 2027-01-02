from django.urls import path
from . import views

app_name= 'inventario'
urlpatterns = [
    path("crear/", views.crear_producto, name='crear_producto'),
    path("consultar/", views.consultar_producto, name='consultar_producto'),
    path("ficha/<int:producto_id>/", views.ficha_producto, name='ficha_producto'),
    path("registrar_movimiento/", views.registrar_movimiento, name="registrar_movimiento"),
    path("actualizar/<int:producto_id>/", views.actualizar_producto, name="actualizar_producto"),
    path("dar_baja/<int:producto_id>/", views.dar_baja_producto, name="dar_baja_producto"),
    path("dar_alta/<int:producto_id>/", views.dar_alta_producto, name="dar_alta_producto"),
]
