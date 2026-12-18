<p align="center"><img src="assets/demo.gif" alt="ARA 1878 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1878 logo" width="120"></p>

# ARA 1878 — Parking Planner

**Preço, caminhada e limite de altura de cada vaga — escolha antes de rodar.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1878/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1878 compara opções de estacionamento para sua estadia: aplica preço por hora contra o teto diário, filtra por altura do veículo e vagas livres, pontua preço contra caminhada, cobertura e recarga elétrica e indica o melhor custo-benefício.

- Dark premium dashboard with its own parking bay grid hero, accent `#60a5fa`
- Trilingual interface EN (default) / PT / ES with selector and saved preference
- CLI (`demo`, `plan`, `grafico`, `serve`, `--version`) + local JSON API
- Deterministic offline demo, zero dependencies, standard library only (Python)

## Interface

![ARA 1878](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

```bash
./bin/ara1878 demo
./bin/ara1878 plan exemplo/options.json
./bin/ara1878 grafico assets/grafico.svg
./bin/ara1878 serve   # http://127.0.0.1:18780
make check
```

## Demo determinística

```text
ARA 1878 — Parking Planner (demo, 2026-12-18)
- Central Garage         score  68.2  good      cost 30.00 · walk 4 min · 42 free · max 2.1 m · covered · EV
- Riverside Lot          score  56.5  good      cost 17.50 · walk 11 min · 18 free · max 3.5 m
- Station Park           score  69.3  good      cost 25.00 · walk 6 min · 7 free · max 2.0 m · covered · EV
- Old Town Bays          score   0.0  full      cost 21.00 · walk 8 min · 0 free · max 2.6 m
- Mall Deck              score  64.9  good      cost 35.00 · walk 3 min · 65 free · max 2.2 m · covered · EV
Best: Station Park · 17.50 · 6 min · warnings: full_option
```

## Exemplo de entrada

See [`exemplo/options.json`](exemplo/options.json). Dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Edite o JSON e passe ao comando `plan`, ou envie via POST para `/api/plan`.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1878","porta":18780}` |
| GET | `/api/demo` | resultado da demo determinística |
| POST | `/api/plan` | planeja a partir de JSON como o exemplo |

## Testes

```bash
make check
```

Os testes cobrem o núcleo de domínio, a API local, a interface trilíngue (dicionários EN/PT/ES com chaves idênticas, seletor, preferência salva, inglês padrão) e estes três READMEs linkados entre si.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1`, sem conta, sem telemetria, sem CDN e sem requisição externa. Seus dados nunca saem desta máquina.

## Limites honestos

Preços e vagas livres são os números que você digita — sem feed ao vivo. Confirme preço, altura máxima e horários com o operador antes de ir.

## Licença

MIT — veja [LICENSE](LICENSE). Copyright (c) 2026 allyxzs.
