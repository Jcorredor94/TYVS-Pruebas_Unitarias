# Ciclo TDD aplicado, patrón AAA y Given–When–Then

Este documento evidencia **cómo** se desarrollaron las pruebas, no solo el resultado
final. Cubre el criterio de la rúbrica *"Aplica correctamente TDD, patrón AAA y
Given–When–Then"*.

---

## 1. Ciclo TDD (Red → Green → Refactor)

El Desarrollo Dirigido por Pruebas consiste en escribir **primero la prueba que
falla**, luego el **mínimo código** para que pase y finalmente **refactorizar**
sin romper las pruebas. A continuación se documenta el ciclo seguido para la
funcionalidad *"aplicar cupón de descuento al total del carrito"*.

### 🔴 RED — Escribir una prueba que falla

Se escribió la prueba antes de existir la lógica de cupones:

```python
def test_total_con_cupon_aplica_descuento_y_luego_iva(self, carrito_vacio, producto_laptop):
    carrito_vacio.agregar(producto_laptop, 1)        # subtotal 2500
    total = carrito_vacio.total(cupon="PROMO20")
    assert total == 2380.0                            # (2500 - 500) * 1.19
```

En este punto el método `total()` no aceptaba el parámetro `cupon`, por lo que la
prueba fallaba (`TypeError`). **Esto es lo esperado en la fase RED.**

### 🟢 GREEN — Implementar el mínimo código para pasar

Se agregó el parámetro `cupon` y la lógica mínima en `carrito.py`:

```python
def total(self, cupon: str | None = None) -> float:
    if self.esta_vacio():
        return 0.0
    base = self.subtotal()
    if cupon:
        base = round(base - self.aplicar_cupon(cupon), 2)
    impuesto = round(base * self._iva, 2)
    return round(base + impuesto, 2)
```

La prueba pasa a verde.

### 🔵 REFACTOR — Mejorar el diseño sin romper pruebas

- Se extrajo la tabla de cupones a la constante `_CUPONES`.
- Se centralizó la validación del cupón en `aplicar_cupon()` (normaliza mayúsculas
  y espacios, y valida que el código exista).
- Se re-ejecutó toda la suite: **todas las pruebas siguen en verde.**

Este mismo ciclo (RED → GREEN → REFACTOR) se repitió para depósitos, retiros,
transferencias y validaciones.

---

## 2. Patrón AAA (Arrange – Act – Assert)

Cada prueba está organizada en tres bloques claramente comentados:

| Fase | Significado | Ejemplo en el código |
|------|-------------|----------------------|
| **Arrange** | Preparar el escenario y los datos | crear la `Cuenta`, los `Producto`, el `Carrito` (a menudo vía *fixtures* en `conftest.py`) |
| **Act** | Ejecutar la acción bajo prueba | `cuenta.depositar(250.0)` |
| **Assert** | Verificar el resultado esperado | `assert cuenta.saldo == 1250.0` |

Ejemplo completo:

```python
def test_deposito_incrementa_el_saldo(self, cuenta_con_saldo):
    # Act
    nuevo_saldo = cuenta_con_saldo.depositar(250.0)
    # Assert
    assert nuevo_saldo == 1250.0
    assert cuenta_con_saldo.movimientos[-1] == "DEPOSITO +250.00"
```

(La fase *Arrange* está encapsulada en la fixture `cuenta_con_saldo`.)

---

## 3. Given–When–Then

Cada prueba documenta su intención de negocio con la estructura
**Dado–Cuando–Entonces**, presente en el *docstring*:

> **Given (Dado)** una cuenta con saldo 1000,
> **When (Cuando)** se retiran 400,
> **Then (Entonces)** el saldo queda en 600.

Esto hace que las pruebas sean comprensibles incluso para un cliente o
*stakeholder* no técnico, y sirvan como documentación viva del comportamiento
del sistema.
