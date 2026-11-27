from decimal import Decimal
from django.shortcuts import render
from .models import Insumo, ProductoMenu, RubroApertura


def dashboard(request):
    productos = ProductoMenu.objects.prefetch_related("ingredientes__insumo").order_by("nombre")
    insumos = Insumo.objects.order_by("nombre")
    rubros = RubroApertura.objects.order_by("categoria", "nombre")
    total_apertura = sum((r.subtotal for r in rubros), Decimal("0.00")).quantize(Decimal("0.01"))
    reserva_contingencia = (total_apertura * Decimal("0.15")).quantize(Decimal("0.01"))
    context = {
        "productos": productos,
        "insumos": insumos,
        "rubros": rubros,
        "total_apertura": total_apertura,
        "reserva_contingencia": reserva_contingencia,
    }
    return render(request, "inventario/dashboard.html", context)


def cotizador_apertura(request):
    rubros = RubroApertura.objects.order_by("categoria", "nombre")
    total_apertura = sum((r.subtotal for r in rubros), Decimal("0.00")).quantize(Decimal("0.01"))
    reserva_contingencia = (total_apertura * Decimal("0.15")).quantize(Decimal("0.01"))
    context = {
        "rubros": rubros,
        "total_apertura": total_apertura,
        "reserva_contingencia": reserva_contingencia,
    }
    return render(request, "inventario/cotizador.html", context)