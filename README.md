# CafeStock & Costeo

Sistema web desarrollado con **Django 6** y **PostgreSQL 16** (contenedorizado con Docker) para el control de inventario, costeo de recetas (escandallos), análisis de márgenes de ganancia y estimación de capital de apertura para cafeterías.

## Características principales

- **Control de Insumos y Alertas de Stock:** Registro de materias primas (`Insumo`) con cálculo automático de costo unitario (`DecimalField`), control de stock mínimo y alertas visuales ante existencias bajas.
- **Costeo de Recetas y Márgenes:** Definición de productos del menú (`ProductoMenu`) e ingredientes (`DetalleReceta`) con cálculo de costo de producción y margen porcentual de ganancia.
- **Movimientos de Inventario:** Trazabilidad de entradas, ventas, ajustes y mermas (`MovimientoStock`) con actualización del stock disponible.
- **Cotizador de Apertura:** Estimación de inversión inicial (`RubroApertura`) por categoría, cálculo de subtotal por rubro y reserva sugerida de contingencia del **15 %**.
- **Panel Operativo y Administración:** Dashboard web con Bootstrap 5 en `/` y `/cotizador/`, respaldado por el panel administrativo de Django en `/admin/` con `ModelAdmin` y `TabularInline`.

## Stack tecnológico

- **Backend:** Python, Django 6
- **Base de datos:** PostgreSQL 16 (Docker / Alpine)
- **Frontend:** HTML5, Bootstrap 5 (CDN), plantillas Django
- **Control de versiones:** Git y GitHub

## Arquitectura del modelo de datos

- `Insumo`: Gestiona unidad base, contenido neto, costo de compra, stock actual y stock mínimo.
- `ProductoMenu` y `DetalleReceta`: Relacionan cada producto del menú con sus insumos y cantidades requeridas para calcular costos y márgenes.
- `MovimientoStock`: Registra movimientos de inventario vinculados a los insumos.
- `RubroApertura`: Agrupa rubros iniciales (`EQUIPO`, `MOBILIARIO`, `INSUMOS`, `OPERACION`) para calcular la inversión total y el colchón de contingencia.

## Puesta en marcha en local

1. **Clonar el repositorio y activar el entorno virtual:**
   ```bash
   git clone [https://github.com/Marcela0686/cafeteria-gestor-costos.git]
   cd cafeteria-gestor-costos
   python -m venv venv
   # En Windows (PowerShell):
   .\venv\Scripts\Activate.ps1

## Capturas de pantalla

![Panel Operativo y Cotizador de Apertura](screenshots/dashboard.png)

![Vista del Cotizador de Apertura](screenshots/cotizador.png)

![Panel de Administración de Django](screenshots/admin.png)