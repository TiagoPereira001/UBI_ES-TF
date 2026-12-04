# Sprint 5

[Índice](../README.md) · [← Apresentação do Sprint 4](apresentacao-sprint-4.md) · [Apresentação final →](apresentacao-sprint-5.md)

De 17 de novembro a 11 de dezembro (quatro semanas, como diz o enunciado). É o último sprint e acaba na entrega final. Product Owner: Rui Machado. Scrum Master: Tiago Pereira.

## Objetivo

Entregar a versão `v1.0.0`: as sete áreas do enunciado cobertas, os 14 ecrãs além do login ligados à API, a IA com modelo local (Gemma 4 no LM Studio via `./ligar.sh` / `ligar.bat`), o refactoring, o deploy automático, o manual e a apresentação final.

## O enunciado, ponto por ponto

Verificado a 30 de novembro contra o `SE_Project.pdf` e o código na `main` (`v1.0.0`).

### Restrições

| O enunciado pede | Estado |
|---|---|
| Back-end e front-end, com frameworks modernos | Cumprido: Django REST Framework e React |
| Pode integrar serviços de terceiros (APIs) | Cumprido: modelo local (Gemma 4 no LM Studio; Ollama com `--ia-docker`); Gemini ou Claude opcionais ([IA no sistema](../04-arquitetura/ia.md)) |
| Pelo menos 8 interfaces além do CRUD e do login | Cumprido: **14** ecrãs ligados à API (02 a 15); o login é o 01; o 00 é boas-vindas |
| Estilo arquitetural justificado, com wireframes e mockups | Cumprido ([D1](../04-arquitetura/decisoes.md), Figma) |
| Tudo no Jira, com acesso para os docentes | Jira atualizado. **Por confirmar** (só a equipa) que os dois docentes têm acesso |
| Requisitos levantados com o Character.ai | Cumprido: cinco entrevistas ([EDS-55](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-55)) |
| Pelo menos uma ferramenta de IA para programar | Cumprido: Claude Code ([EDS-12](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-12)) e o Registo de Uso de IA |
| Rotação de Scrum Master e de Product Owner, documentada | Cumprido: contrato, [EDS-1](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-1), objetivos no Jira e [Equipa e papéis](equipa-e-papeis.md) |
| Presença de todos nas aulas | Cumprido: EDS-19 a EDS-23, com o resumo de cada sprint; o do Sprint 5 fecha-se a 11/12 |

### Quadros do Jira

| O enunciado pede | Estado |
|---|---|
| Product Backlog, To Do, In Progress, Done | Cumprido: backlog e as colunas A fazer, Fazendo, Feito |
| Artifacts: links para wireframes, mockups, diagramas, GitHub e documentos | Cumprido: epic [EDS-2](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-2) |
| SCRUM: provas de daily, planning, review e retrospetiva | Cumprido: registos dos Sprints 1 a 5 no epic [EDS-3](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-3) (vale 15 % da nota, C1) |
| Team Contract | Cumprido no `.tex` e no Confluence. PDF recompilado a 23/11 |

### Funcionalidades das sete áreas

| Área | Estado |
|---|---|
| Pedidos | Cumprido: submeter, categorizar, etiquetar, pesquisar, filtrar, editar e versões (US-01 a US-05; US-03) |
| Priorização | Cumprido: ordem, votos, sugestão com IA, impacto e esforço |
| Product backlog | Cumprido: product backlog, sprint backlog, estados, atribuir a equipas |
| Roadmap | Cumprido: roadmap e releases (08), milestones e dependências (09) |
| Requisitos | Cumprido: gerar user stories (10), rastreabilidade (11) |
| Colaboração | Cumprido: comentários, notificações, menções, espaço de equipa (13) |
| Dashboards | Cumprido: métricas (14), carga das equipas e progresso (15) |

### Metodologia e resultados

| O enunciado pede | Estado |
|---|---|
| Cinco sprints, o último de quatro semanas, apresentação oral em cada um | Cumprido |
| Personas, cenários e user stories | Cumprido |
| Protótipo (wireframes) | Cumprido |
| Arquitetura e desenho de software | Cumprido |
| Modelação: casos de uso, classes, atividades, sequência | Cumprido |
| Mockups | Cumprido no Figma; os mockups 04, 05, 08 a 11 e 13 a 15 foram acertados a 23/11 com o que a aplicação mostra |
| Programação e refactoring | Cumprido: três refactorings com o antes e o depois ([EDS-192](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-192)) |
| Testes, integração e entrega contínuas | Cumprido: testes e CI; deploy automático validado no CI, com as imagens públicas no ghcr.io ([EDS-196](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-196)) |

### O que só a equipa pode fechar

Acesso dos docentes ao Jira (confirmar). Os pushes de cada um, com a sua conta, já estão feitos; a release [`v1.0.0`](https://github.com/TiagoPereira001/UBI_ES-TF/releases/tag/v1.0.0) está publicada; as cerimónias e as presenças estão no Jira. Falta ensaiar a apresentação oral (11/12).

## Sprint backlog

| Cartão | O quê | Pontos | Quem | Ecrãs |
|---|---|---|---|---|
| [EDS-185](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-185) | Cliente de IA unificado (Gemini/Claude) | 3 | Tiago | 05 |
| [EDS-199](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-199) | Modelo local (Gemma 4 no LM Studio) | 3 | Tiago | 05 |
| [EDS-186](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-186) | Editar pedidos e ver versões (US-03) | 5 | Tiago | 04 |
| [EDS-196](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-196) | Deploy automático depois dos testes | 5 | Tiago | |
| [EDS-198](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-198) | Entrega final e versão `v1.0.0` | 2 | Tiago | |
| [EDS-187](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-187) | Roadmap visual e releases (US-14, US-15) | 8 | Rui | 08, 09 |
| [EDS-188](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-188) | Milestones e dependências (US-16, US-17) | 5 | Rui | 08, 09 |
| [EDS-189](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-189) | Gerar user stories com critérios (US-18) | 5 | Marcus | 10 |
| [EDS-190](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-190) | Rastreabilidade (US-19) | 5 | Marcus | 11 |
| [EDS-191](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-191) | Espaço de cada equipa (US-24) | 5 | João | 13 |
| [EDS-192](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-192) | Refactoring e revisão do código | 3 | João | |
| [EDS-193](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-193) | Manual de utilização | 3 | João | todos |
| [EDS-194](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-194) | Métricas do dashboard (US-25 a US-27) | 5 | Felipe | 14 |
| [EDS-195](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-195) | Carga das equipas e progresso (US-28, US-29) | 3 | Felipe | 15 |
| [EDS-197](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-197) | Apresentação final em LaTeX | 3 | Rui e Tiago | |

São **63 pontos** (60 + EDS-199).

## Como se divide o código

Cada pessoa fica com um módulo, do servidor ao ecrã, com testes e a página da wiki.

| Quem | Módulo | Pasta no servidor | Ecrãs |
|---|---|---|---|
| Tiago | IA (local e nuvem), pedidos (versões), deploy | `backend/ia/`, `backend/pedidos/`, `.github/workflows/` | 04, 05 |
| Rui | Roadmap | `backend/roadmap/` | 08, 09 |
| Marcus | Requisitos | `backend/requisitos/` | 10, 11 |
| João | Colaboração (espaço de equipa), refactoring, manual | `backend/colaboracao/` | 13 |
| Felipe | Métricas | `backend/metricas/` | 14, 15 |

Ordem dos pushes: **Tiago → Rui → Marcus → João → Felipe**. Uns módulos usam os outros.

## Calendário

| Semana | O que deve estar pronto |
|---|---|
| 17 a 20 nov | Planning; IA e base do roadmap |
| 23 a 27 nov | Código das sete áreas; ponto de situação a meio do sprint |
| 30 nov a 4 dez | Pushes pela ordem acima; deploy a validar no CI |
| 7 a 11 dez | Manual, ensaio, Review, Retrospetiva e `v1.0.0` |

## Cerimónias

Daily [EDS-44](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-44), Planning [EDS-45](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-45), Review [EDS-46](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-46), Retrospetiva [EDS-47](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-47), Presenças [EDS-23](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-23).

## Ver também

- [Apresentação final](apresentacao-sprint-5.md)
- [Sprint 4](sprint-4.md)
- [Sprints](sprints.md)
- [Estado atual](../currentstate.md)
