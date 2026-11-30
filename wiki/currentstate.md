# Estado atual

[Índice](README.md) · [Visão do produto →](01-produto/visao.md)

Última atualização: 30 de novembro de 2026, Sprint 5 · entrega `v1.0.0`.

Esta página diz onde o projeto está. Quem mexe no projeto (pessoa ou agente de IA) atualiza-a quando alguma coisa muda.

## Sprint em curso

**Sprint 5**, de 17 de novembro a 11 de dezembro (quatro semanas, acaba na entrega final). Product Owner: Rui Machado. Scrum Master: Tiago Pereira. Ver [Sprint 5](07-scrum/sprint-5.md).

Objetivo cumprido: a versão [`v1.0.0`](https://github.com/TiagoPereira001/UBI_ES-TF/releases/tag/v1.0.0). As sete áreas do enunciado cobertas, 14 ecrãs além do login ligados à API, IA com Gemma 4 em local, refactoring, deploy, manual e [apresentação final](07-scrum/apresentacao-sprint-5.md).

O Sprint 4 fechou a 16 de novembro com a apresentação e a versão `v0.4.0`.

## Feito

- Personas, cenários e 29 user stories no Jira, revistos com as entrevistas no Character.ai. Ver [personas](01-produto/personas.md).
- Wireframes de baixa fidelidade dos 15 ecrãs no Figma. Ver [wireframes](03-prototipo/wireframes.md).
- Diagramas UML no FigJam; fontes em `docs/entregaveis/sprint-3/modelacao/`. Ver [modelação](05-modelacao/casos-de-uso.md).
- Casos de uso por ator e classes por persona. Ver [classes](05-modelacao/classes.md).
- Requisitos não funcionais em LaTeX: `docs/entregaveis/sprint-3/requisitos_nao_funcionais.tex`.
- Código: Django REST + React + PostgreSQL em Docker; monólito modular pelas sete áreas.
- Testes e CI (ruff, cobertura mínima 90 %). Números: 225 no servidor, 80 no front-end, cobertura 96 %.
- Sprint 4: oito ecrãs na API (01 a 07 e 12), priorização com IA, backlog, quadro, colaboração. Ver [desenho](04-arquitetura/desenho.md).
- Sprint 5: ecrãs 08 a 11 e 13 a 15 na API; edição e versões (US-03); roadmap com milestones e dependências; requisitos e rastreabilidade; espaço de equipa; métricas e carga; IA local (Gemma 4 no LM Studio via `./ligar.sh` / `ligar.bat`); deploy no workflow. Ver [Sprint 5](07-scrum/sprint-5.md).
- Apresentação final em `docs/entregaveis/sprint-5/apresentacao/`: **7 diapositivos essenciais** (~5–6 min, alinhados com o repositório e aulas teóricas T02–T09) em LaTeX/Beamer pronto para Overleaf (`apresentacao_final.tex` + `apresentacao_final.pdf` compilado com zero avisos), mais versão PowerPoint (`apresentacao_final.pptx`).
- Código documentado: cabeçalhos nos módulos e docstrings curtas nas funções/classes principais.
- Todos fizeram push do seu módulo com a sua conta (Rui, Marcus, João, Felipe); documentos finais e auditoria na `main`; CI verde; imagens Docker públicas no ghcr.io.
- Release [`v1.0.0`](https://github.com/TiagoPereira001/UBI_ES-TF/releases/tag/v1.0.0) publicada a 30 de novembro.
- Manual de utilização em [manual](08-entrega/manual.md).

## Por fazer (só a equipa)

- Registos das cerimónias e das presenças (Sprints 1 a 5) no Jira. Vale 15 % da nota (C1).
- Confirmar o acesso dos docentes ao Jira.
- Ensaiar a apresentação (máximo 5 minutos); o PDF já está compilado na pasta (também no Overleaf).

## Decisões em aberto

- Na apresentação: `./ligar.sh` ou `ligar.bat` (Gemma 4 no LM Studio, fora do Docker); `--ia-docker` se precisarem do Ollama. Sem modelo, a sugestão usa a regra local ([IA no sistema](04-arquitetura/ia.md)).

## Onde está cada coisa

| O quê | Onde |
|---|---|
| Trabalho do dia a dia | [Jira, projeto EDS](https://ubi-team-ebw5rr6y.atlassian.net/jira/software/projects/EDS/boards/3) |
| Wireframes | [Figma](https://www.figma.com/design/VGH6pNIEVkvzY6QtVo8gcr), página Baixa Fidelidade |
| Diagramas | [FigJam](https://www.figma.com/board/czxBO7U14mX4uEDGr29P41) |
| Documentos entregues (PDF, LaTeX) | `docs/entregaveis/` |
| Arranque | `./ligar.sh` / `ligar.bat` (ver [como correr](06-codigo/como-correr.md)) |
| Código | `backend/` e `frontend/` |
| Release final | [v1.0.0](https://github.com/TiagoPereira001/UBI_ES-TF/releases/tag/v1.0.0) |
| Esta documentação | `wiki/` |

## Ver também

- [Índice da wiki](README.md)
- [Sprint 5](07-scrum/sprint-5.md)
- [Apresentação final](07-scrum/apresentacao-sprint-5.md)
- [AGENTS.md](../AGENTS.md)
