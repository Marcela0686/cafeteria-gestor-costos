from django.shortcuts import render
from .models import Insumo, ProductoMenu


def dashboard(request):
    productos = ProductoMenu.objects.prefetch_related("ingredientes__insumo").order_by("nombre")
    insumos = Insumo.objects.order_by("nombre")
    context = {
        "productos": productos,
        "insumos": insumos,
    }
    return render(request, "inventario/dashboard.html", context)