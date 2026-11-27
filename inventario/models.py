from decimal import Decimal
from django.db import models


class Insumo(models.Model):
    UNIDADES = [
        ("g", "Gramos (g)"),
        ("ml", "Mililitros (ml)"),
        ("pieza", "Pieza (pz)"),
    ]

    nombre = models.CharField(max_length=120, unique=True)
    unidad_base = models.CharField(max_length=10, choices=UNIDADES, default="g")
    contenido_neto = models.DecimalField(max_digits=10, decimal_places=2)
    costo_compra = models.DecimalField(max_digits=10, decimal_places=2)
    stock_actual = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))
    stock_minimo = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("0.00"))

    def __str__(self):
        return f"{self.nombre} ({self.stock_actual} {self.unidad_base})"

    @property
    def costo_por_unidad(self):
        if self.contenido_neto > 0:
            return (self.costo_compra / self.contenido_neto).quantize(Decimal("0.0001"))
        return Decimal("0.0000")

    @property
    def tiene_stock_bajo(self):
        return self.stock_actual <= self.stock_minimo


class ProductoMenu(models.Model):
    nombre = models.CharField(max_length=120, unique=True)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.nombre} - ${self.precio_venta}"

    def costo_produccion(self):
        total = Decimal("0.00")
        for item in self.ingredientes.select_related("insumo"):
            total += item.subtotal_costo()
        return total.quantize(Decimal("0.01"))

    def margen_ganancia_porcentaje(self):
        if self.precio_venta > 0:
            utilidad = self.precio_venta - self.costo_produccion()
            return ((utilidad / self.precio_venta) * Decimal("100")).quantize(Decimal("0.01"))
        return Decimal("0.00")


class DetalleReceta(models.Model):
    producto = models.ForeignKey(
        ProductoMenu,
        on_delete=models.CASCADE,
        related_name="ingredientes",
    )
    insumo = models.ForeignKey(
        Insumo,
        on_delete=models.PROTECT,
        related_name="usos_en_receta",
    )
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        unique_together = ("producto", "insumo")

    def __str__(self):
        return f"{self.producto.nombre}: {self.cantidad} {self.insumo.unidad_base} de {self.insumo.nombre}"

    def subtotal_costo(self):
        return (self.cantidad * self.insumo.costo_por_unidad).quantize(Decimal("0.01"))


class MovimientoStock(models.Model):
    TIPOS = [
        ("COMPRA", "Compra / Entrada"),
        ("VENTA", "Venta / Salida"),
        ("MERMA", "Merma / Desperdicio"),
    ]

    insumo = models.ForeignKey(Insumo, on_delete=models.CASCADE, related_name="movimientos")
    tipo = models.CharField(max_length=10, choices=TIPOS)
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)
    nota = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.tipo} - {self.cantidad} {self.insumo.unidad_base} de {self.insumo.nombre}"

    def save(self, *args, **kwargs):
        es_nuevo = self.pk is None
        super().save(*args, **kwargs)
        if es_nuevo:
            if self.tipo == "COMPRA":
                self.insumo.stock_actual += self.cantidad
            elif self.tipo in ("VENTA", "MERMA"):
                self.insumo.stock_actual -= self.cantidad
            self.insumo.save(update_fields=["stock_actual"])


class RubroApertura(models.Model):
    CATEGORIAS = [
        ("EQUIPO", "Equipo y Cafetería"),
        ("MOBILIARIO", "Mobiliario y Barra"),
        ("INSUMOS", "Stock Inicial de Apertura"),
        ("OPERACION", "Permisos y Arranque"),
    ]

    nombre = models.CharField(max_length=140)
    categoria = models.CharField(max_length=15, choices=CATEGORIAS, default="EQUIPO")
    cantidad = models.DecimalField(max_digits=10, decimal_places=2, default=Decimal("1.00"))
    costo_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    notas = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.nombre} ({self.get_categoria_display()})"

    @property
    def subtotal(self):
        return (self.cantidad * self.costo_unitario).quantize(Decimal("0.01"))