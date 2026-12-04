# TDD — Casos de Prueba y Criterios de Aceptación

Ejecución obligatoria: `python -B -m unittest discover -v` (código de salida 0).

## T-001 (`multiply`)
- Positivos: `multiply(6, 7) == 42`
- Signos mixtos y negativos: `multiply(-4, 3) == -12`, `multiply(4, -3) == -12`, `multiply(-4, -3) == 12`
- Cero y enteros grandes: `multiply(0, 999) == 0`, `multiply(10**30, -3) == -3 * 10**30`

## T-002 (`clamp`)
- Dentro del rango: `clamp(5, 1, 10) == 5`
- En límites exactos: `clamp(1, 1, 10) == 1`, `clamp(10, 1, 10) == 10`
- Fuera de rango (inferior y superior, incluyendo negativos): `clamp(-5, -2, 3) == -2`, `clamp(9, -2, 3) == 3`
- Rango invertido: `clamp(5, 10, 1)` lanza `ValueError`

## T-003 (`distance`)
- Orden ascendente y descendente: `distance(3, 10) == 7`, `distance(10, 3) == 7`
- Con negativos: `distance(-4, 5) == 9`, `distance(-8, -2) == 6`
- Iguales: `distance(4, 4) == 0`
