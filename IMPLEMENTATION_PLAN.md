# IMPLEMENTATION_PLAN.md

> **Propósito:** Fuente de verdad en disco para ejecución continua entre **Chief (Rakazo)** y **T3 Code**. Cada tarea se ejecuta en un worktree limpio desde `origin/develop`.

---

## 1. Panel de Control

```yaml
PROJECT_NAME: "rakazo-chief-public-pilot"
REPO_URL: "https://github.com/GilbertrdzDev/rakazo-chief-public-pilot"
GITHUB_USER: "GilbertrdzDev"
STATUS: "COMPLETED"          # RUNNING | PAUSED | BLOCKED | COMPLETED
PAUSE_REASON: ""
TARGET_BRANCH: "develop"
RELEASE_BRANCH: "main"
AUTONOMY_MODE: "full-send"   # full-send | full-stop
REQUIRED_CHECK: "unit"
DEFAULT_ORCHESTRATOR: "codex"
DELEGATE_PROVIDER: "antigravity"
TEST_COMMAND: "python -B -m unittest discover -v"
MAX_TURNS_PER_TASK: 20
MAX_ATTEMPTS_PER_TASK: 2
```

---

## 2. Documentación Fuente (GDD + SDD + TDD)
- **GDD:** `docs/gdd.md`
- **SDD:** `docs/sdd.md`
- **TDD:** `docs/tdd.md`

---

## 3. Cola de Tareas Atómicas

> Estados: `[ ]` Pendiente · `[/]` En progreso · `[x]` Completada · `[!]` Bloqueada

- [x] **T-001** · Implementar multiplicación entera con signo (`multiply`)
  - **Depends on:** ninguna
  - **Referencia docs:** `docs/gdd.md` · `docs/sdd.md` · `docs/tdd.md#T-001`
  - **Criterio de terminado:** Tests TDD de `T-001` agregados en `test_arithmetic.py`, `python -B -m unittest discover -v` en verde (exit 0), sin debilitar tests previos, PR a `develop` con CI `unit` verde y fusionado.

- [x] **T-002** · Implementar acotación inclusiva de enteros (`clamp`)
  - **Depends on:** `T-001`
  - **Referencia docs:** `docs/gdd.md` · `docs/sdd.md` · `docs/tdd.md#T-002`
  - **Criterio de terminado:** Tests TDD de `T-002` agregados en `test_arithmetic.py` (incluyendo `ValueError` para rango invertido), `python -B -m unittest discover -v` en verde (exit 0), PR a `develop` con CI `unit` verde y fusionado.

- [x] **T-003** · Implementar distancia entera absoluta (`distance`)
  - **Depends on:** `T-002`
  - **Referencia docs:** `docs/gdd.md` · `docs/sdd.md` · `docs/tdd.md#T-003`
  - **Criterio de terminado:** Tests TDD de `T-003` agregados en `test_arithmetic.py`, `python -B -m unittest discover -v` en verde (exit 0), `STATUS: "COMPLETED"`, PR a `develop` con CI `unit` verde y fusionado.

---

## 4. Bitácora de Ejecución

| Fecha | Task ID | PR / Commit | Resultado | Notas para el siguiente agente |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-04 | T-001 | `chief/T-001-r2-a1` | Local tests passed | Gilbert authorized restarting the T-001 counter on 2026-12-04. Cycle 2, attempt 1. `python -B -m unittest discover -v` exited 1 in Red with four missing-`multiply` errors, then exited 0 with all seven tests passing. |
| 2026-12-04 | T-002 | `chief/T-002-a1` | Local tests passed | Attempt 1. `python -B -m unittest discover -v` exited 1 in Red with four missing-`clamp` errors, then exited 0 with all 11 tests passing. |
| 2026-12-04 | T-003 | `chief/T-003-a1` | Local tests passed | Attempt 1. `python -B -m unittest discover -v` ran 14 tests in Red and exited 1 with three missing-`distance` import errors. Green and final validation exited 0 with all 14 tests passing. |
