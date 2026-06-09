"""
Módulo de carrito de compras.

Contiene la entidad `Producto` y el agregado `Carrito`, que calcula subtotales,
aplica descuentos por cupón e impuestos. Concentra reglas de negocio aritméticas,
ideales para probar con el patrón AAA y casos límite (cupones inválidos,
cantidades negativas, etc.).
"""

from __future__ import annotations

from dataclasses import dataclass


class ErrorDeCarrito(Exception):
    """Excepción base del dominio del carrito."""


@dataclass(frozen=True)
class Producto:
    """Producto con identificador, nombre y precio unitario (inmutable)."""

    sku: str
    nombre: str
    precio: float

    def __post_init__(self) -> None:
        if not self.sku or not str(self.sku).strip():
            raise ErrorDeCarrito("El SKU del producto es obligatorio.")
        if not self.nombre or not str(self.nombre).strip():
            raise ErrorDeCarrito("El nombre del producto es obligatorio.")
        if isinstance(self.precio, bool) or not isinstance(self.precio, (int, float)):
            raise ErrorDeCarrito("El precio debe ser numérico.")
        if self.precio <= 0:
            raise ErrorDeCarrito("El precio debe ser mayor que cero.")


# Cupones soportados -> porcentaje de descuento (0.10 = 10%).
_CUPONES = {
    "BIENVENIDA10": 0.10,
    "PROMO20": 0.20,
    "BLACKFRIDAY": 0.35,
}

# Impuesto al valor agregado por defecto (19% en Colombia).
IVA_POR_DEFECTO = 0.19


class Carrito:
    """Carrito de compras que acumula productos y calcula totales."""

    def __init__(self, iva: float = IVA_POR_DEFECTO) -> None:
        if iva < 0 or iva > 1:
            raise ErrorDeCarrito("El IVA debe expresarse como fracción entre 0 y 1.")
        self._iva = iva
        # Estructura interna: {sku: (producto, cantidad)}
        self._items: dict[str, tuple[Producto, int]] = {}

    def agregar(self, producto: Producto, cantidad: int = 1) -> None:
        """Agrega `cantidad` unidades de `producto`. Si ya existe, las suma."""
        if not isinstance(producto, Producto):
            raise ErrorDeCarrito("Solo se pueden agregar instancias de Producto.")
        if isinstance(cantidad, bool) or not isinstance(cantidad, int):
            raise ErrorDeCarrito("La cantidad debe ser un entero.")
        if cantidad <= 0:
            raise ErrorDeCarrito("La cantidad debe ser mayor que cero.")

        if producto.sku in self._items:
            _, actual = self._items[producto.sku]
            self._items[producto.sku] = (producto, actual + cantidad)
        else:
            self._items[producto.sku] = (producto, cantidad)

    def quitar(self, sku: str) -> None:
        """Elimina por completo un producto del carrito por su SKU."""
        if sku not in self._items:
            raise ErrorDeCarrito(f"El producto '{sku}' no está en el carrito.")
        del self._items[sku]

    @property
    def cantidad_items(self) -> int:
        """Cantidad total de unidades en el carrito."""
        return sum(cant for _, cant in self._items.values())

    def esta_vacio(self) -> bool:
        return len(self._items) == 0

    def subtotal(self) -> float:
        """Suma de (precio * cantidad) de todos los productos, sin impuestos."""
        total = sum(prod.precio * cant for prod, cant in self._items.values())
        return round(total, 2)

    def aplicar_cupon(self, codigo: str) -> float:
        """Devuelve el monto de descuento que produce `codigo` sobre el subtotal."""
        if not isinstance(codigo, str):
            raise ErrorDeCarrito("El cupón debe ser una cadena.")
        clave = codigo.strip().upper()
        if clave not in _CUPONES:
            raise ErrorDeCarrito(f"Cupón inválido: '{codigo}'.")
        return round(self.subtotal() * _CUPONES[clave], 2)

    def total(self, cupon: str | None = None) -> float:
        """Total final = (subtotal - descuento) + IVA sobre la base con descuento.

        Si el carrito está vacío, el total es 0.
        """
        if self.esta_vacio():
            return 0.0
        base = self.subtotal()
        if cupon:
            base = round(base - self.aplicar_cupon(cupon), 2)
        impuesto = round(base * self._iva, 2)
        return round(base + impuesto, 2)
