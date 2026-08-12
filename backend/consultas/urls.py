from django.urls import path

from . import views


urlpatterns = [
    path("health/", views.health),
    path("consultas/", views.historico),
    path("consultas/cnpj/", views.consultar_cnpj),
]
