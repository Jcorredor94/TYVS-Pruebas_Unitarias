"""
Configuración compartida de pytest (fixtures reutilizables).

Las fixtures encapsulan la fase *Arrange* (preparación) del patrón AAA para
varios casos de prueba, evitando duplicación y dejando los tests más legibles.
"""

import pytest

from tienda.carrito import Carrito, Producto
from tienda.cuenta import Cuenta


@pytest.fixture
def cuenta_con_saldo() -> Cuenta:
    """Cuenta de 'Ana' con un saldo inicial de 1000.0."""
    return Cuenta(titular="Ana", saldo_inicial=1000.0)


@pytest.fixture
def cuenta_vacia() -> Cuenta:
    """Cuenta de 'Beto' con saldo 0.0."""
    return Cuenta(titular="Beto")


@pytest.fixture
def producto_laptop() -> Producto:
    return Producto(sku="LAP-001", nombre="Laptop", precio=2500.0)


@pytest.fixture
def producto_mouse() -> Producto:
    return Producto(sku="MOU-002", nombre="Mouse", precio=50.0)


@pytest.fixture
def carrito_vacio() -> Carrito:
    """Carrito con IVA por defecto (19%) y sin productos."""
    return Carrito()
