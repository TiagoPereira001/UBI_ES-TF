# Testes

[Índice](../README.md) · [← Estrutura do código](estrutura.md) · [Git, commits e versões →](git.md)

## Correr

Com Docker, depois de `./ligar.sh` ou `ligar.bat` (ver [como correr](como-correr.md)):

```bash
docker compose exec backend python manage.py test
docker compose exec frontend npm test
```

Sem Docker:

```bash
cd backend && .venv/bin/python manage.py test
cd frontend && npm test
```

No Docker os testes do back-end correm em PostgreSQL; sem Docker e no GitHub Actions correm em SQLite. Passam nos dois.

O GitHub Actions corre os dois em cada push para a `main` e em cada pull request (`.github/workflows/ci.yml`). Com os testes verdes, publica também as imagens Docker no ghcr.io.

## Qualidade do código

No back-end o GitHub Actions corre também:

- **ruff**, que verifica o estilo, a ordem dos imports e erros comuns (as regras estão em `backend/pyproject.toml`);
- **coverage**, que mede que parte do código os testes percorrem. Se a cobertura descer dos 90 %, o push fica vermelho.

Para correr o mesmo no teu computador, sem Docker:

```bash
cd backend
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/ruff check .
.venv/bin/coverage run manage.py test
.venv/bin/coverage report
```

## Números

| Onde | Quantos |
|---|---|
| Servidor | 226 |
| Ecrãs (front-end) | 80 |
| Cobertura do servidor | 96 % (mínimo no CI: 90 %) |

## O que já está testado

**Back-end:**

- pedidos: estados (US-12), etiquetas, votos, parecidos, edição e versões (US-03), CSRF e segredos;
- priorização: ordem, estimativas, capacidade, sugestão de IA com alternativa local (US-06, US-08, US-09);
- backlog: product backlog, sprints, quadro, equipas (US-10, US-11, US-13);
- colaboração: comentários, menções, notificações, espaço de equipa (US-21 a US-24);
- roadmap: releases, milestones, dependências sem ciclos, avisos (US-14 a US-17);
- requisitos: propostas e aceitação de user stories, rastreabilidade (US-18, US-19);
- métricas: lead/cycle time, por release, carga das equipas (US-25 a US-29);
- contas e dados de exemplo; pasta `ia/` (LM Studio / Gemma, Gemini, Claude) sem chamar a rede a sério.

**Front-end:**

- menu e os 15 ecrãs dos wireframes;
- pedidos, detalhe com versões, priorização, planear e quadro, notificações e conversa;
- roadmap e release (milestones, dependências, lançar);
- gerar user stories, rastreabilidade, espaço de equipa, dashboard e carga;
- `api.js`: CSRF, JSON, erros do servidor.

## Regra

Cada cartão de código traz testes novos. Um push com testes a falhar não fica na `main`.

## Ver também

- [Requisitos não funcionais](../02-requisitos/requisitos-nao-funcionais.md)
- [Git, commits e versões](git.md)
