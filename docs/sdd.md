# SDD — Especificación de Diseño

## Contratos públicos en `arithmetic.py`
- Conservar intactas `add(left: int, right: int) -> int` y `subtract(left: int, right: int) -> int`.
- `multiply(left: int, right: int) -> int`: devuelve el producto entero exacto `left * right` (incluyendo signos negativos, cero y enteros arbitrariamente grandes).
- `clamp(value: int, low: int, high: int) -> int`: si `low > high`, lanza `ValueError("low must be <= high")`; en caso contrario devuelve `min(max(value, low), high)`.
- `distance(left: int, right: int) -> int`: devuelve `abs(left - right)` como entero no negativo.

## Restricciones
- Solo librería estándar de Python 3.
- Sin dependencias externas ni cambios en `.github/workflows/pilot.yml`.
