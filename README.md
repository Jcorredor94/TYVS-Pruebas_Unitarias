# TYVS — Pruebas Unitarias y Métricas de Cobertura (Unidad 3)

Evidencia técnica del proyecto integrador de **Testing y Validación de Software**.
Aplica los fundamentos de **automatización de pruebas unitarias** sobre un sistema
base (mini e-commerce `tienda`), integrando **TDD**, los patrones **AAA** y
**Given–When–Then**, y **métricas de cobertura de código** dentro de un repositorio
de control de versiones.

> **Resultado de la última ejecución:** ✅ 58 pruebas aprobadas · **100 % de cobertura**
> (umbral exigido: > 75 %).

---

## 1. Conceptos evidenciados

| Concepto                                              | Dónde se evidencia                                                                               |
| ----------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| **Verificación** ("¿construimos bien el producto?")   | Pruebas unitarias por componente que comprueban que cada unidad cumple su especificación         |
| **Validación** ("¿construimos el producto correcto?") | Escenarios _Given–When–Then_ que describen el comportamiento esperado del negocio                |
| **Aseguramiento de la calidad**                       | Cobertura ≥ 75 % automatizada, pipeline CI que bloquea regresiones, documentación y trazabilidad |
| **TDD / AAA / Given–When–Then**                       | `docs/01_TDD_AAA_GWT.md`                                                                         |
| **Trazabilidad**                                      | `docs/02_matriz_trazabilidad.md`                                                                 |

---

## 2. Estructura del proyecto

```
TYVS-Pruebas_Unitarias/
├── src/
│   └── tienda/                  # Sistema Bajo Prueba (SUT)
│       ├── __init__.py
│       ├── validadores.py       # funciones puras de validación
│       ├── cuenta.py            # billetera del cliente (saldo, depósitos, retiros)
│       └── carrito.py           # producto + carrito (descuentos, IVA, totales)
├── tests/                       # Pruebas unitarias automatizadas
│   ├── conftest.py              # fixtures compartidas (fase Arrange del AAA)
│   ├── test_validadores.py
│   ├── test_cuenta.py
│   └── test_carrito.py
├── docs/                        # Documentación y evidencias
│   ├── 01_TDD_AAA_GWT.md        # ciclo TDD + patrones aplicados
│   ├── 02_matriz_trazabilidad.md
│   ├── log_ejecucion_pruebas.txt# log real de la ejecución de pruebas
│   ├── coverage.xml             # métricas de cobertura (formato CI/Sonar)
│   └── cobertura_html/          # reporte navegable (abrir index.html)
├── .github/workflows/ci.yml     # automatización: corre las pruebas en cada push/PR
├── pytest.ini                   # configuración de pytest + cobertura
├── requirements.txt
└── .gitignore
```

---

## 3. Cómo ejecutarlo localmente

### Requisitos

- Python 3.10 o superior (probado en 3.12).

### Pasos

```bash
# 1. (Recomendado) crear y activar un entorno virtual
python -m venv .venv
# En Linux/Mac:
source .venv/bin/activate
# En Windows (PowerShell):
# .venv\Scripts\Activate.ps1

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar TODAS las pruebas con cobertura
pytest
```

`pytest` ya está preconfigurado en `pytest.ini`, por lo que el comando anterior:

- ejecuta las 58 pruebas,
- muestra la cobertura en la terminal (con líneas faltantes),
- genera el reporte HTML en `docs/cobertura_html/index.html`,
- genera `docs/coverage.xml`,
- **falla si la cobertura baja del 75 %**.

### Ver el reporte de cobertura

Abre en el navegador:

```
docs/cobertura_html/index.html
```

### Comandos útiles

```bash
pytest tests/test_cuenta.py        # ejecutar solo un archivo
pytest -k "transferencia"          # ejecutar pruebas que coincidan con un nombre
pytest -q                          # salida resumida
```

---

## 4. Criterios de la rúbrica y dónde se cumplen

| Criterio (rúbrica U3)                                       | Cumplimiento                                                                                 |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------------------- |
| Diseño y calidad de las pruebas (TDD, AAA, Given–When–Then) | `tests/` + `docs/01_TDD_AAA_GWT.md`                                                          |
| Implementación funcional de la automatización               | 58 pruebas que se ejecutan sin falsos positivos/negativos (`docs/log_ejecucion_pruebas.txt`) |
| Estructura e integración del repositorio en GitHub          | Estructura modular `src` / `tests` / `docs` + workflow CI                                    |
| Métricas de cobertura de código (> 75 %)                    | **100 %** — `pytest.ini` con `--cov-fail-under=75`, reportes en `docs/`                      |
| Documentación y trazabilidad                                | Este README + `docs/02_matriz_trazabilidad.md`                                               |

---
