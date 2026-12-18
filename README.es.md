<p align="center"><img src="assets/demo.gif" alt="ARA 1878 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1878 logo" width="120"></p>

# ARA 1878 — Parking Planner

**Precio, caminata y límite de altura de cada plaza — elige antes de dar vueltas.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1878/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1878 compara opciones de aparcamiento para tu estancia: aplica precio por hora frente al tope diario, filtra por altura del vehículo y plazas libres, puntúa precio contra caminata, cobertura y carga eléctrica e indica la mejor relación valor.

- Dark premium dashboard with its own parking bay grid hero, accent `#60a5fa`
- Trilingual interface EN (default) / PT / ES with selector and saved preference
- CLI (`demo`, `plan`, `grafico`, `serve`, `--version`) + local JSON API
- Deterministic offline demo, zero dependencies, standard library only (Python)

## Interfaz

![ARA 1878](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

```bash
./bin/ara1878 demo
./bin/ara1878 plan exemplo/options.json
./bin/ara1878 grafico assets/grafico.svg
./bin/ara1878 serve   # http://127.0.0.1:18780
make check
```

## Demo determinista

```text
ARA 1878 — Parking Planner (demo, 2026-12-18)
- Central Garage         score  68.2  good      cost 30.00 · walk 4 min · 42 free · max 2.1 m · covered · EV
- Riverside Lot          score  56.5  good      cost 17.50 · walk 11 min · 18 free · max 3.5 m
- Station Park           score  69.3  good      cost 25.00 · walk 6 min · 7 free · max 2.0 m · covered · EV
- Old Town Bays          score   0.0  full      cost 21.00 · walk 8 min · 0 free · max 2.6 m
- Mall Deck              score  64.9  good      cost 35.00 · walk 3 min · 65 free · max 2.2 m · covered · EV
Best: Station Park · 17.50 · 6 min · warnings: full_option
```

## Ejemplo de entrada

See [`exemplo/options.json`](exemplo/options.json). Datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión. Edita el JSON y pásalo al comando `plan`, o envíalo por POST a `/api/plan`.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1878","porta":18780}` |
| GET | `/api/demo` | resultado de la demo determinista |
| POST | `/api/plan` | planifica desde un JSON como el ejemplo |

## Pruebas

```bash
make check
```

Las pruebas cubren el núcleo de dominio, la API local, la interfaz trilingüe (diccionarios EN/PT/ES con claves idénticas, selector, preferencia guardada, inglés por defecto) y estos tres README enlazados entre sí.

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1`, sin cuenta, sin telemetría, sin CDN y sin peticiones externas. Tus datos nunca salen de esta máquina.

## Límites honestos

Precios y plazas libres son los números que introduces — sin datos en vivo. Confirma precio, altura máxima y horarios con el operador antes de ir.

## Licencia

MIT — ver [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
