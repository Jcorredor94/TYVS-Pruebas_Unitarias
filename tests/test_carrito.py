"""
Pruebas unitarias del módulo `carrito` (Producto + Carrito).

Cubre creación de productos, agregado/quitado de ítems, subtotales, cupones,
impuestos y totales. Patrón AAA + nomenclatura Given-When-Then.
"""

import pytest

from tienda.carrito import Carrito, ErrorDeCarrito, Producto


class TestProducto:
    def test_producto_valido_se_crea_correctamente(self):
        """Dado un SKU, nombre y precio válidos, cuando se crea el producto,
        entonces sus atributos se asignan correctamente."""
        # Arrange / Act
        producto = Producto(sku="LAP-001", nombre="Laptop", precio=2500.0)
        # Assert
        assert producto.sku == "LAP-001"
        assert producto.precio == 2500.0

    @pytest.mark.parametrize(
        "sku,nombre,precio",
        [
            ("", "Laptop", 100.0),       # SKU vacío
            ("LAP-001", "", 100.0),       # nombre vacío
            ("LAP-001", "Laptop", 0),     # precio cero
            ("LAP-001", "Laptop", -5.0),  # precio negativo
            ("LAP-001", "Laptop", "100"), # precio no numérico
        ],
    )
    def test_producto_con_datos_invalidos_lanza_error(self, sku, nombre, precio):
        """Dado un dato inválido en el producto, cuando se crea,
        entonces se lanza ErrorDeCarrito."""
        with pytest.raises(ErrorDeCarrito):
            Producto(sku=sku, nombre=nombre, precio=precio)


class TestAgregarYQuitar:
    def test_agregar_producto_incrementa_cantidad_de_items(
        self, carrito_vacio, producto_laptop
    ):
        """Dado un carrito vacío, cuando se agregan 2 laptops,
        entonces la cantidad total de ítems es 2."""
        # Act
        carrito_vacio.agregar(producto_laptop, cantidad=2)
        # Assert
        assert carrito_vacio.cantidad_items == 2
        assert carrito_vacio.esta_vacio() is False

    def test_agregar_mismo_producto_suma_cantidades(self, carrito_vacio, producto_mouse):
        """Dado un mouse ya en el carrito, cuando se agrega de nuevo,
        entonces las cantidades se acumulan."""
        # Arrange
        carrito_vacio.agregar(producto_mouse, cantidad=1)
        # Act
        carrito_vacio.agregar(producto_mouse, cantidad=3)
        # Assert
        assert carrito_vacio.cantidad_items == 4

    @pytest.mark.parametrize("cantidad", [0, -1, 1.5, "2", True])
    def test_agregar_con_cantidad_invalida_lanza_error(
        self, carrito_vacio, producto_laptop, cantidad
    ):
        """Dada una cantidad inválida, cuando se agrega al carrito,
        entonces se lanza ErrorDeCarrito."""
        with pytest.raises(ErrorDeCarrito):
            carrito_vacio.agregar(producto_laptop, cantidad=cantidad)

    def test_agregar_objeto_que_no_es_producto_lanza_error(self, carrito_vacio):
        """Dado un objeto que no es Producto, cuando se agrega, entonces falla."""
        with pytest.raises(ErrorDeCarrito):
            carrito_vacio.agregar("no-soy-producto")

    def test_quitar_producto_existente_lo_elimina(self, carrito_vacio, producto_mouse):
        """Dado un producto en el carrito, cuando se quita por SKU,
        entonces el carrito queda vacío."""
        # Arrange
        carrito_vacio.agregar(producto_mouse)
        # Act
        carrito_vacio.quitar("MOU-002")
        # Assert
        assert carrito_vacio.esta_vacio() is True

    def test_quitar_producto_inexistente_lanza_error(self, carrito_vacio):
        """Dado un SKU que no está en el carrito, cuando se quita,
        entonces se lanza ErrorDeCarrito."""
        with pytest.raises(ErrorDeCarrito):
            carrito_vacio.quitar("NO-EXISTE")


class TestCalculosDelCarrito:
    def test_subtotal_suma_precio_por_cantidad(
        self, carrito_vacio, producto_laptop, producto_mouse
    ):
        """Dado un carrito con 1 laptop (2500) y 2 mouse (50 c/u),
        cuando se calcula el subtotal, entonces es 2600."""
        # Arrange
        carrito_vacio.agregar(producto_laptop, 1)
        carrito_vacio.agregar(producto_mouse, 2)
        # Act
        subtotal = carrito_vacio.subtotal()
        # Assert
        assert subtotal == 2600.0

    def test_total_aplica_iva_sobre_subtotal(self, carrito_vacio, producto_mouse):
        """Dado un mouse de 50 con IVA del 19%, cuando se calcula el total,
        entonces es 59.5."""
        # Arrange
        carrito_vacio.agregar(producto_mouse, 1)  # subtotal 50
        # Act
        total = carrito_vacio.total()
        # Assert: 50 + (50 * 0.19) = 59.5
        assert total == 59.5

    def test_total_con_cupon_aplica_descuento_y_luego_iva(
        self, carrito_vacio, producto_laptop
    ):
        """Dado un carrito con subtotal 2500 y el cupón PROMO20 (20%),
        cuando se calcula el total, entonces se descuenta y luego se aplica IVA."""
        # Arrange
        carrito_vacio.agregar(producto_laptop, 1)  # subtotal 2500
        # Act
        total = carrito_vacio.total(cupon="PROMO20")
        # Assert: base = 2500 - 500 = 2000 ; total = 2000 * 1.19 = 2380.0
        assert total == 2380.0

    def test_cupon_invalido_lanza_error(self, carrito_vacio, producto_laptop):
        """Dado un cupón inexistente, cuando se aplica, entonces se lanza ErrorDeCarrito."""
        carrito_vacio.agregar(producto_laptop, 1)
        with pytest.raises(ErrorDeCarrito):
            carrito_vacio.total(cupon="NOEXISTE")

    def test_cupon_no_textual_lanza_error(self, carrito_vacio, producto_laptop):
        """Dado un cupón que no es texto, cuando se aplica, entonces se lanza ErrorDeCarrito."""
        carrito_vacio.agregar(producto_laptop, 1)
        with pytest.raises(ErrorDeCarrito):
            carrito_vacio.aplicar_cupon(12345)

    def test_cupon_es_insensible_a_mayusculas_y_espacios(
        self, carrito_vacio, producto_laptop
    ):
        """Dado el cupón ' promo20 ' con espacios y minúsculas,
        cuando se aplica, entonces se reconoce igual que 'PROMO20'."""
        carrito_vacio.agregar(producto_laptop, 1)
        descuento = carrito_vacio.aplicar_cupon("  promo20 ")
        assert descuento == 500.0

    def test_total_de_carrito_vacio_es_cero(self, carrito_vacio):
        """Dado un carrito vacío, cuando se calcula el total, entonces es 0."""
        assert carrito_vacio.total() == 0.0

    def test_carrito_con_iva_fuera_de_rango_lanza_error(self):
        """Dado un IVA fuera del rango [0,1], cuando se crea el carrito,
        entonces se lanza ErrorDeCarrito."""
        with pytest.raises(ErrorDeCarrito):
            Carrito(iva=1.5)
