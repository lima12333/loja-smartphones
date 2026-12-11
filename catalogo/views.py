from django.shortcuts import get_object_or_404, render
from .models import Smartphone


def lista_smartphones(request):
    smartphones = Smartphone.objects.all()
    return render(
        request,
        "catalogo/lista_smartphones.html",
        {"smartphones": smartphones},
    )


def detalhe_smartphone(request, slug):
    smartphone = get_object_or_404(Smartphone, slug=slug)
    return render(
        request,
        "catalogo/detalhe_smartphone.html",
        {"smartphone": smartphone},
    )


def quem_somos(request):
    return render(request, "catalogo/quem_somos.html")


def politica_trocas(request):
    return render(request, "catalogo/politica_trocas.html")
