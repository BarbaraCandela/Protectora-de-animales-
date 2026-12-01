from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina_inicial, name="pagina_inicial"),
    path("inicio/", views.pagina_protegida, name="pagina_protegida"),
    path("crear_cuenta/", views.crear_cuenta, name="crear_cuenta"),
]
