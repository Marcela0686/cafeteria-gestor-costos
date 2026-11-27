from django.contrib import admin
from .models import DetalleReceta, Insumo, MovimientoStock, ProductoMenu, RubroApertura


class DetalleRecetaInline(admin.TabularInline):
    model = DetalleReceta
    extra = 1


@admin.register(Insumo)
class InsumoAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "unidad_base",
        "contenido_neto",
        "costo_compra",
        "costo_por_unidad",
        "stock_actual",
        "stock_minimo",
        "tiene_stock_bajo",
    )
    list_filter = ("unidad_base",)
    search_fields = ("nombre",)


@admin.register(ProductoMenu)
class ProductoMenuAdmin(admin.ModelAdmin):
    list_display = (
        "nombre",
        "precio_venta",
        "costo_produccion",
        "margen_ganancia_porcentaje",
        "activo",
    )
    list_filter = ("activo",)
    search_fields = ("nombre",)
    inlines = [DetalleRecetaInline]


@admin.register(MovimientoStock)
class MovimientoStockAdmin(admin.ModelAdmin):
    list_display = ("fecha", "tipo", "insumo", "cantidad", "nota")
    list_filter = ("tipo", "fecha")
    search_fields = ("insumo__nombre", "nota")

@admin.register(RubroApertura)
class RubroAperturaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "categoria", "cantidad", "costo_unitario", "subtotal")
    list_filter = ("categoria",)
    search_fields = ("nombre", "notas")