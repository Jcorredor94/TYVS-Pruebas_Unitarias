# Matriz de trazabilidad: pruebas ↔ componentes del sistema

Cubre el criterio de la rúbrica *"Documenta pruebas, resultados y relación con los
componentes del sistema"* y *"Trazables frente a los componentes del sistema"*.

Cada componente del Sistema Bajo Prueba (SUT) está cubierto por uno o más casos de
prueba. La cobertura medida es del **100 %** (ver `coverage.xml` / `cobertura_html`).

| Componente (módulo) | Unidad / método | Caso(s) de prueba | Tipo de verificación |
|---------------------|-----------------|-------------------|----------------------|
| `validadores.py` | `es_email_valido()` | `TestEsEmailValido::test_email_con_formato_correcto_retorna_true`, `...incorrecto_retorna_false` | Formato válido / inválido, valores no textuales |
| `validadores.py` | `fuerza_contrasena()` | `TestFuerzaContrasena::*` | Clasificación fuerte/media/débil + `TypeError` |
| `validadores.py` | `normalizar_texto()` | `TestNormalizarTexto::*` | Colapso de espacios + `TypeError` |
| `cuenta.py` | `Cuenta.__init__()` | `TestCreacionCuenta::*` | Saldo inicial, titular vacío, saldo negativo |
| `cuenta.py` | `Cuenta.depositar()` | `TestDeposito::*` | Incremento de saldo, montos inválidos |
| `cuenta.py` | `Cuenta.retirar()` | `TestRetiro::*` | Descuento, saldo insuficiente, caso límite (saldo exacto) |
| `cuenta.py` | `Cuenta.transferir()` | `TestTransferencia::*` | Transferencia exitosa, sin saldo, a sí misma, destino inválido |
| `carrito.py` | `Producto` | `TestProducto::*` | Creación válida, datos inválidos |
| `carrito.py` | `Carrito.agregar()` / `quitar()` | `TestAgregarYQuitar::*` | Acumulación, cantidades/objetos inválidos, eliminación |
| `carrito.py` | `Carrito.subtotal()` / `total()` / `aplicar_cupon()` | `TestCalculosDelCarrito::*` | Subtotal, IVA, cupones, carrito vacío, IVA fuera de rango |

## Resumen de cobertura (último run)

```
Name                        Stmts   Miss  Cover
------------------------------------------------
src/tienda/__init__.py          1      0   100%
src/tienda/carrito.py          63      0   100%
src/tienda/cuenta.py           44      0   100%
src/tienda/validadores.py      31      0   100%
------------------------------------------------
TOTAL                         139      0   100%

58 passed
```

> El umbral exigido por la guía es **> 75 %**; el proyecto alcanza **100 %**.
