from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina_inicial, name="pagina_inicial"),
    path("inicio/", views.pagina_protegida, name="pagina_protegida"),
    path("crear_cuenta/", views.crear_cuenta, name="crear_cuenta"),
    path("consultar_cuentas/", views.consultar_cuentas, name="consultar_cuentas"),
    path("detalle_cuenta/<int:perfil_id>/", views.detalle_cuenta, name="detalle_cuenta"),
    path("actualizar_cuenta/<int:perfil_id>/", views.actualizar_cuenta, name="actualizar_cuenta"),
    path("dar_baja_cuenta/<int:perfil_id>/", views.dar_baja_cuenta, name="dar_baja_cuenta"),
]   
