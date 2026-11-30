from django.urls import path
from . import views

urlpatterns = [
    path("", views.pagina_inicial, name="pagina_inicial"),
    path("inicio/", views.pagina_protegida, name="pagina_protegida"),
]