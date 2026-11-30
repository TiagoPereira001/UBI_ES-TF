# Arquitetura

[Índice](../README.md) · [← Mockups](../03-prototipo/mockups.md) · [Registo de decisões →](decisoes.md)

Diagrama: [FigJam](https://www.figma.com/board/czxBO7U14mX4uEDGr29P41), diagrama 1. Cartão: [EDS-153](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-153).

## Estilo: monólito modular, cliente-servidor com API REST

```mermaid
flowchart LR
    spa["Browser: aplicação React"] -->|"HTTPS / JSON"| api["API REST (Django REST Framework)"]
    subgraph servidor["Servidor Django"]
        api --> contas["Contas"]
        api --> pedidos["Pedidos"]
        api --> outros["Priorização, Backlog, Roadmap, Requisitos, Colaboração, Métricas"]
        pedidos --> historico["Histórico de estados"]
        outros --> adaptador["Adaptador de IA"]
    end
    historico --> bd[("Base de dados")]
    contas --> bd
    adaptador -.-> ia["Serviço de IA"]
```

- **Browser:** React, com os ecrãs dos wireframes (00 a 15).
- **Servidor:** um só projeto Django. Cada área do produto é um módulo (uma app Django): `contas`, `pedidos`, `priorizacao`, `backlog`, `roadmap`, `requisitos`, `colaboracao`, `metricas`, mais a pasta `ia/`.
- **Camadas dentro de cada módulo:** a API só trata do HTTP (`api.py`), as regras ficam nos serviços (`servicos.py`), os modelos só guardam dados (`models.py`).
- **Base de dados:** PostgreSQL no Docker; SQLite quando se corre sem Docker ou na CI.
- **Docker:** contentores na mesma rede (`db`, `backend`, `frontend`), levantados com `./ligar.sh` ou `ligar.bat`. A IA por omissão é o LM Studio no computador; com `--ia-docker` entra também o `ollama`. O código está montado nos contentores e recarrega sozinho. Com testes verdes, o CI publica imagens no ghcr.io (`docker-compose.publicado.yml`).
- **Serviços de fora** (IA, email): sempre atrás de um adaptador com tempo limite. A IA usa Gemma 4 no LM Studio por omissão, com Gemini/Claude opcionais e regra local de reserva ([IA no sistema](ia.md)). O email, em desenvolvimento, aparece no terminal do back-end.

## Porque é a melhor escolha para nós

| Opção | Ficou? | Porquê |
|---|---|---|
| Monólito modular | Sim | Somos cinco, com poucos sprints de código. Um servidor instala-se, testa-se e corre de uma vez. Os módulos separam as áreas, por isso cada pessoa trabalha na sua. Um módulo pode sair para um serviço próprio mais tarde, porque só fala com os outros pela sua interface. |
| Microserviços | Não | Cada serviço precisava de deploy, base de dados e comunicação próprios. Mais tempo em infraestrutura do que em funcionalidades, e o enunciado não pede essa escala. |
| Páginas geradas no servidor | Não | O roadmap, a priorização e o quadro são de arrastar, e o aviso de parecidos aparece enquanto se escreve. Isso pede uma interface que reaja sem recarregar. |

## Módulos, ecrãs e user stories

| Módulo | Ecrãs | User stories | Estado |
|---|---|---|---|
| Contas | 00, 01 | US-30 | Feito (`v1.0.0`) |
| Pedidos | 02, 03, 04 | US-01 a US-05 | Feito (inclui etiquetas e versões) |
| Priorização | 05 | US-06 a US-09 | Feito (IA local + regra local) |
| Backlog | 06, 07 | US-10 a US-13 | Feito |
| Roadmap | 08, 09 | US-14 a US-17 | Feito |
| Requisitos | 10, 11 | US-18, US-19 | Feito |
| Colaboração | 04, 12, 13 | US-21 a US-24 | Feito (espaço de equipa no 13) |
| Métricas | 14, 15 | US-25 a US-29 | Feito |
| `ia/` | — | US-08, US-18 | Feito (Gemma 4 / Gemini / Claude) |

## Ver também

- [Registo de decisões](decisoes.md)
- [Desenho de software](desenho.md)
- [Requisitos não funcionais](../02-requisitos/requisitos-nao-funcionais.md)
- [Estrutura do código](../06-codigo/estrutura.md)
