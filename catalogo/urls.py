from django.urls import path
from . import views

app_name = "catalogo"

urlpatterns = [
    path("", views.lista_smartphones, name="lista"),
    path("smartphone/<slug:slug>/", views.detalhe_smartphone, name="detalhe"),
    path("quem-somos/", views.quem_somos, name="quem_somos"),
    path("politica-de-trocas/", views.politica_trocas, name="politica_trocas"),
]
