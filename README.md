<div align="center">

# Pedidos e Roadmap

**Um sistema para gerir pedidos de funcionalidades e o roadmap de um produto.**

Trabalho de grupo de Engenharia de Software · UBI · 2026/27 · Docentes: Nuno Pombo e Carlos Cunha

![Django](https://img.shields.io/badge/Django-5.2-0c4b33?logo=django&logoColor=white)
![React](https://img.shields.io/badge/React-18-087ea4?logo=react&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-compose-1d63ed?logo=docker&logoColor=white)
[![Testes](https://github.com/TiagoPereira001/UBI_ES-TF/actions/workflows/ci.yml/badge.svg)](https://github.com/TiagoPereira001/UBI_ES-TF/actions/workflows/ci.yml)
![Testes](https://img.shields.io/badge/testes-226%20%2B%2080-2e7d32)

[Jira](https://ubi-team-ebw5rr6y.atlassian.net/jira/software/projects/EDS/boards/3) ·
[Confluence](https://ubi-team-ebw5rr6y.atlassian.net/wiki/spaces/EDS/overview) ·
[Wireframes (Figma)](https://www.figma.com/design/VGH6pNIEVkvzY6QtVo8gcr) ·
[Diagramas (FigJam)](https://www.figma.com/board/czxBO7U14mX4uEDGr29P41) ·
[Wiki](wiki/README.md) ·
[Estado atual](wiki/currentstate.md)

<br>

<img src="docs/imagens/app-pedidos.png" alt="Lista de pedidos da aplicação" width="900">

</div>

## O que é

É o *Feature Request & Product Roadmap Management System* que o enunciado propõe. Os clientes submetem pedidos de funcionalidades e votam nos dos outros. A equipa de produto analisa-os, prioriza-os (à mão, por votos ou com uma sugestão de IA), monta o backlog e o sprint e mostra o que vem a seguir no roadmap. Pelo caminho geram-se user stories a partir dos pedidos, comenta-se e acompanha-se tudo em dashboards.

Os requisitos vieram de entrevistas às cinco personas no Character.ai (Sofia, Marta, Ricardo, Diogo e Helena). O dia a dia do trabalho está no Jira, e aqui ficam o código e os documentos.

## A aplicação

Catorze ecrãs além do login falam com a API (02 a 15): pedidos, priorização, backlog e quadro, roadmap e release, requisitos e rastreabilidade, notificações, espaço da equipa, dashboard e carga das equipas. O enunciado pede pelo menos oito.

<table>
  <tr>
    <td width="50%"><img src="docs/imagens/app-novo-pedido.png" alt="Novo pedido com aviso de pedidos parecidos"></td>
    <td width="50%"><img src="docs/imagens/app-detalhe-pedido.png" alt="Detalhe de um pedido com histórico e mudança de estado"></td>
  </tr>
  <tr>
    <td><b>Novo pedido.</b> Enquanto se escreve o título aparecem os pedidos parecidos, para votar em vez de duplicar.</td>
    <td><b>Detalhe do pedido.</b> Votos, histórico de estados, conversa e, para quem gere o produto, a mudança de estado.</td>
  </tr>
  <tr>
    <td><img src="docs/imagens/app-priorizacao.png" alt="Ecrã de priorização com sugestão da IA"></td>
    <td><img src="docs/imagens/app-pedidos.png" alt="Lista de pedidos com filtros"></td>
  </tr>
  <tr>
    <td><b>Priorização.</b> A sugestão da IA aparece ao lado, e a decisão é sempre de quem prioriza.</td>
    <td><b>Pedidos.</b> Pesquisa, filtros por estado e categoria, e ordenação.</td>
  </tr>
</table>

## Como correr

As instruções servem para **macOS** e **Windows**. Em cada passo há o comando dos dois sistemas.

### 1. O que instalar (os dois PCs)

| | macOS | Windows |
|---|---|---|
| Contentores | [Docker Desktop](https://www.docker.com/products/docker-desktop/) para Mac | [Docker Desktop](https://www.docker.com/products/docker-desktop/) para Windows |
| IA (recomendado) | [LM Studio](https://lmstudio.ai) | [LM Studio](https://lmstudio.ai) |
| Terminal | Terminal (ou iTerm) | PowerShell ou **cmd** |

O Docker Desktop tem de estar instalado. O script abre-o se ainda não estiver a correr. O LM Studio é recomendado (a IA corre no PC, fora do Docker). Sem LM Studio podes na mesma usar a app com `--sem-ia` ou `--ia-docker` (secção 4).

### 2. Primeira vez: descarregar o modelo Gemma 4 (~7 GB)

Só é preciso **uma vez** por computador, depois de instalar o LM Studio.

**macOS**

```bash
~/.lmstudio/bin/lms get google/gemma-4-e4b
```

**Windows** (PowerShell ou cmd)

```bat
"%USERPROFILE%\.lmstudio\bin\lms.exe" get google/gemma-4-e4b
```

### 3. Arranque (comando principal)

Abre o terminal **na pasta do repositório** e corre:

| Sistema | Comando |
|---|---|
| **macOS** | `./ligar.sh` |
| **Windows** | `ligar.bat` |

No Windows podes também fazer duplo clique em `ligar.bat`.

O script (nos dois sistemas) faz o mesmo:

1. Abre o **Docker Desktop** se for preciso e espera que fique pronto.
2. Abre o **LM Studio**, inicia o servidor em `127.0.0.1:1234` e carrega `google/gemma-4-e4b`.
3. Sobe a **app em Docker** (PostgreSQL + Django + React) e liga o back-end à IA em `host.docker.internal:1234`.
4. Quando o front-end estiver pronto, abre o browser em **http://localhost:5173**.

| O quê | Endereço |
|---|---|
| Aplicação | http://localhost:5173 |
| API | http://localhost:8000/api/ |
| Admin Django | http://localhost:8000/admin/ |

O código está montado nos contentores: ao guardares um ficheiro em `backend/` ou `frontend/`, o servidor recarrega sozinho (macOS e Windows).

### 4. Opções do script (macOS e Windows)

| macOS | Windows | O que faz |
|---|---|---|
| `./ligar.sh` | `ligar.bat` | **Recomendado.** App no Docker + IA no LM Studio (no PC). |
| `./ligar.sh --ia-docker` | `ligar.bat --ia-docker` | App + Ollama/Gemma **dentro** do Docker (não precisa de LM Studio; 1.ª vez ~10 GB). Costuma ser mais lento. |
| `./ligar.sh --sem-ia` | `ligar.bat --sem-ia` | Só a app. Usa a regra local (ou Gemini/Claude se houver chave no `.env`). |
| `./ligar.sh --parar` | `ligar.bat --parar` | Para os contentores e o servidor do LM Studio. |

Para parar com a app a correr no terminal: **Ctrl+C** (macOS e Windows). Para apagar a base e recomeçar do zero (nos dois):

```bash
docker compose down -v
```

Depois volta a correr `./ligar.sh` ou `ligar.bat`.

### 5. Contas de teste (iguais nos dois PCs)

Criadas automaticamente ao arrancar (palavra-passe = nome + `123`):

| Utilizador | Palavra-passe | Papel |
|---|---|---|
| `sofia` | `sofia123` | Cliente |
| `marta` | `marta123` | Product manager |
| `ricardo` | `ricardo123` | Product Owner |
| `diogo` | `diogo123` | Programador |
| `helena` | `helena123` | Gestor de projeto |
| `admin` | `admin123` | Administrador (`/admin/`) |

### 6. Como experimentar a IA (macOS e Windows)

1. Corre `./ligar.sh` (**macOS**) ou `ligar.bat` (**Windows**) e espera o browser abrir.
2. Entra como **`ricardo` / `ricardo123`** (só o Product Owner pede sugestões e gera user stories).
3. **Priorização** → **Pedir sugestão da IA**. O post-it deve dizer *Sugestão feita pelo Gemma 4 (local)*. Aceita se quiseres mudar a ordem.
4. **Requisitos → Gerar user stories**: escolhe um pedido aprovado → **Gerar propostas**.

A primeira resposta pode demorar; as seguintes são mais rápidas. Se aparecer "regra local", a IA não respondeu a tempo ou o LM Studio não ficou ligado. Vê a janela do terminal (ou da linha de comandos) onde correste o script.

### 7. Testes (macOS e Windows)

Com a app a correr, abre **outro** terminal na pasta do projeto:

```bash
docker compose exec backend python manage.py test
docker compose exec frontend npm test
```

Estes comandos são iguais nos dois sistemas (precisam do Docker a correr).

### Mais detalhe

- Manual por ecrã: [manual de utilizador](wiki/08-entrega/manual.md)
- IA (LM Studio, Ollama, Gemini, Claude): [IA no sistema](wiki/04-arquitetura/ia.md)
- Correr sem Docker / mais comandos: [como correr](wiki/06-codigo/como-correr.md) · [testes](wiki/06-codigo/testes.md)

## Arquitetura

<img src="docs/imagens/diagramas/01-arquitetura.png" alt="Diagrama da arquitetura" width="900">

Escolhemos um monólito modular: uma aplicação React fala por HTTPS/JSON com uma API em Django REST Framework, que guarda os dados em PostgreSQL. A API está dividida em módulos que correspondem às sete áreas do produto, mais contas e a pasta `ia/`. Os serviços de fora (IA, email) ficam atrás de um adaptador com tempo limite, para a aplicação continuar se falharem.

Para uma equipa de cinco pessoas e um semestre, um só servidor é mais simples de montar, testar e pôr a correr do que vários serviços, e os módulos separados deixam dividir o trabalho sem pisar o código uns dos outros. As regras do negócio ficam em `servicos.py` de cada módulo, e a API só trata do HTTP. As razões de cada escolha estão em [decisões](wiki/04-arquitetura/decisoes.md).

## Modelação

Todos os diagramas estão no [FigJam](https://www.figma.com/board/czxBO7U14mX4uEDGr29P41), com a fonte em Mermaid em [`docs/entregaveis/sprint-3/modelacao/`](docs/entregaveis/sprint-3/modelacao/) e a explicação na [wiki](wiki/05-modelacao/casos-de-uso.md).

### Por persona

Há um diagrama de casos de uso por ator e, ao lado, os recursos que essa pessoa usa: as classes do sistema, com o ecrã do wireframe e o módulo da arquitetura onde cada uma aparece. Os casos que fazem parte do cenário da persona estão marcados com a etiqueta do cenário (C1 a C6). Nos recursos, as classes de cabeçalho escuro já existem no código.

| Persona | O que faz no sistema |
|---|---|
| Sofia Ferreira, cliente | Regista-se, pesquisa, submete pedidos (e vê os parecidos), vota, acompanha o estado, comenta e recebe notificações |
| Marta Lopes, product manager | Regista pedidos com a origem, categoriza, muda o estado, vê o roadmap e planeia a release |
| Ricardo Almeida, Product Owner | Prioriza o backlog (com sugestão da IA, se quiser), estima, planeia o sprint, gera user stories e aceita o que está concluído |
| Diogo Martins, programador | Vê o estado e o histórico, comenta, estima o esforço, liga o trabalho ao pedido e vê a rastreabilidade |
| Helena Costa, gestora de projeto | Acompanha o roadmap, o lead time e o cycle time, a carga das equipas, e atribui trabalho às equipas |

Exemplo, a Sofia:

<table>
  <tr>
    <td width="50%"><img src="docs/imagens/diagramas/02a-casos-de-uso-sofia.png" alt="Casos de uso da Sofia"></td>
    <td width="50%"><img src="docs/imagens/diagramas/08a-recursos-sofia.png" alt="Classes que a Sofia usa"></td>
  </tr>
  <tr>
    <td align="center">2a. Casos de uso</td>
    <td align="center">8a. Recursos (classes)</td>
  </tr>
</table>

As outras quatro personas:

<details>
<summary><b>Marta Lopes</b>, product manager</summary>
<br>

Ecrãs 02, 03, 04, 08, 09 e 14.

<table>
  <tr>
    <td width="50%"><img src="docs/imagens/diagramas/02b-casos-de-uso-marta.png" alt="Casos de uso de Marta Lopes"></td>
    <td width="50%"><img src="docs/imagens/diagramas/08b-recursos-marta.png" alt="Classes que Marta Lopes usa"></td>
  </tr>
  <tr>
    <td align="center">2b. Casos de uso</td>
    <td align="center">8b. Recursos (classes)</td>
  </tr>
</table>
</details>

<details>
<summary><b>Ricardo Almeida</b>, Product Owner</summary>
<br>

Ecrãs 05, 06, 07 e 10. O Serviço de IA só aparece aqui: pedir sugestão estende a priorização, e sem ela o Ricardo prioriza à mão.

<table>
  <tr>
    <td width="50%"><img src="docs/imagens/diagramas/02c-casos-de-uso-ricardo.png" alt="Casos de uso de Ricardo Almeida"></td>
    <td width="50%"><img src="docs/imagens/diagramas/08c-recursos-ricardo.png" alt="Classes que Ricardo Almeida usa"></td>
  </tr>
  <tr>
    <td align="center">2c. Casos de uso</td>
    <td align="center">8c. Recursos (classes)</td>
  </tr>
</table>
</details>

<details>
<summary><b>Diogo Martins</b>, programador</summary>
<br>

Ecrãs 04, 07 e 11.

<table>
  <tr>
    <td width="50%"><img src="docs/imagens/diagramas/02d-casos-de-uso-diogo.png" alt="Casos de uso de Diogo Martins"></td>
    <td width="50%"><img src="docs/imagens/diagramas/08d-recursos-diogo.png" alt="Classes que Diogo Martins usa"></td>
  </tr>
  <tr>
    <td align="center">2d. Casos de uso</td>
    <td align="center">8d. Recursos (classes)</td>
  </tr>
</table>
</details>

<details>
<summary><b>Helena Costa</b>, gestora de projeto</summary>
<br>

Ecrãs 08, 11, 13, 14 e 15.

<table>
  <tr>
    <td width="50%"><img src="docs/imagens/diagramas/02e-casos-de-uso-helena.png" alt="Casos de uso de Helena Costa"></td>
    <td width="50%"><img src="docs/imagens/diagramas/08e-recursos-helena.png" alt="Classes que Helena Costa usa"></td>
  </tr>
  <tr>
    <td align="center">2e. Casos de uso</td>
    <td align="center">8e. Recursos (classes)</td>
  </tr>
</table>
</details>

### Comportamento do sistema

<table>
  <tr>
    <td width="40%"><img src="docs/imagens/diagramas/06-estados-do-pedido.png" alt="Estados de um pedido"></td>
    <td width="60%"><img src="docs/imagens/diagramas/04-atividades-triagem.png" alt="Atividades da triagem de um pedido"></td>
  </tr>
  <tr>
    <td><b>6. Estados de um pedido</b> (US-12). Os mesmos nomes no Jira, nos ecrãs e no código.</td>
    <td><b>4. Atividades.</b> A triagem de um pedido, desde que chega até ser aprovado ou rejeitado.</td>
  </tr>
  <tr>
    <td><img src="docs/imagens/diagramas/07-sequencia-submeter-pedido.png" alt="Sequência de submeter pedido"></td>
    <td><img src="docs/imagens/diagramas/03-sequencia-sugestao-ia.png" alt="Sequência da sugestão de prioridade"></td>
  </tr>
  <tr>
    <td><b>7. Sequência.</b> Submeter um pedido com o aviso de pedidos parecidos.</td>
    <td><b>3. Sequência.</b> Sugestão de prioridade, e o que acontece quando a IA falha.</td>
  </tr>
</table>

<details>
<summary><b>5. Modelo de dados</b></summary>
<br>
<img src="docs/imagens/diagramas/05-modelo-de-dados.png" alt="Modelo de dados" width="900">
</details>

## Equipa

| Nome | Número |
|---|---|
| Felipe Fogaça | 53394 |
| João Vitor | 53396 |
| Marcus Fernandes | 52822 |
| Rui Machado | 53867 |
| Tiago Pereira | 55019 |

## Sprints

| Sprint | Datas | Product Owner | Scrum Master | O que se fez |
|---|---|---|---|---|
| 1 | 21 set a 14 out | Tiago Pereira | Rui Machado | Equipa, contrato, Jira, produto decidido, primeira proposta de personas, cenários e user stories |
| 2 | 12 a 23 out | Felipe Fogaça | João Vitor | Entrevistas às cinco personas no Character.ai, personas e user stories revistas, wireframes |
| 3 | 23 a 26 out | João Vitor | Marcus Fernandes | Requisitos não funcionais, arquitetura, modelação UML, wireframes corrigidos, base do código, testes, CI e Docker |
| 4 | 2 a 16 nov | Marcus Fernandes | Felipe Fogaça | Priorizar, planear e colaborar: oito ecrãs ligados à API, sugestão de prioridade com IA, qualidade no CI e o aspeto dos mockups |
| 5 | 17 nov a 11 dez | Rui Machado | Tiago Pereira | Sete áreas cobertas, 14 ecrãs na API, IA local (Gemma 4), refactoring, deploy e entrega final (`v1.0.0`) |

Cada um é Product Owner uma vez e Scrum Master uma vez, nunca os dois no mesmo sprint. A apresentação oral é no fim de cada sprint. A do Sprint 1 e a do Sprint 2 fizeram-se juntas, porque é o mesmo produto.

## O que está neste repositório

| Pasta | O que é |
|---|---|
| `backend/` | API em Django REST Framework, um módulo por área (`contas`, `pedidos`, `priorizacao`, `backlog`, `colaboracao`, `roadmap`, `requisitos`, `metricas`) e a ligação à IA (`ia`), com 226 testes |
| `frontend/` | Aplicação React com os 15 ecrãs dos wireframes e 80 testes |
| `docker-compose.yml` | Levanta o projeto inteiro: PostgreSQL, back-end e front-end na mesma rede |
| `.github/workflows/` | Integração contínua: corre os testes em cada push e pull request |
| `wiki/` | Documentação em Markdown: produto, requisitos, protótipo, arquitetura, modelação, código e Scrum. Começa no [índice](wiki/README.md) |
| `AGENTS.md` | Regras para quem trabalha no repositório, pessoas ou ferramentas de IA |
| `docs/entregaveis/contrato/` | Contrato de equipa (o `.tex` é a versão de referência) |
| `docs/entregaveis/sprint-1/` | Análise do produto: papéis, sete áreas, personas, cenários e user stories |
| `docs/entregaveis/sprint-2/` | Guião das entrevistas no Character.ai e primeiros rascunhos dos ecrãs |
| `docs/entregaveis/sprint-3/` | Wireframes em PNG, diagramas em Mermaid e requisitos não funcionais |
| `docs/entregaveis/sprint-5/apresentacao/` | Diapositivos da apresentação final em LaTeX (Beamer), prontos para o Overleaf |
| `docs/imagens/` | Imagens deste README |
| `docs/entregaveis/guia-jira/` | Guia para usar o nosso Jira |
| `docs/entregaveis/registo-ia/` | Onde registamos o uso de IA |
| `certificados-scrum/` | Print do Certiprof de cada um |

As personas, os cenários e as user stories revistas depois das entrevistas estão no Jira, nos epics Personas (EDS-150), Cenários (EDS-151) e User stories (EDS-152), com as capturas e o texto de cada conversa no cartão EDS-55. Os `.tex` compilam no Overleaf com pdfLaTeX (duas vezes, para os números de página ficarem certos).

## Como trabalhamos no Git

Trabalhamos na única branch, `main`. Antes de começar, atualiza-a:

```bash
git switch main
git pull
```

Cada pessoa faz commit e push do seu trabalho com a sua conta. Depois do push, um colega revê o trabalho. Não usamos pull requests. Os testes correm antes do push e o GitHub Actions tem de ficar verde depois dele.

As mensagens de commit seguem os [Conventional Commits](https://www.conventionalcommits.org/pt-br), sem emojis: `tipo(âmbito): descrição`.

```bash
git commit -m "feat(pedidos): aviso de pedidos parecidos"
```

Palavras-passe reais e chaves de API não entram no repositório. Se a IA ajudou, regista-se em `docs/entregaveis/registo-ia/registo_uso_ia.tex`. A tabela dos tipos está em [Git e versões](wiki/06-codigo/git.md#mensagens-de-commit).

Cada sprint fecha com uma versão numerada: uma tag no Git e uma release no GitHub. As versões publicadas são `v0.3.0`, `v0.4.0` e a entrega final [`v1.0.0`](https://github.com/TiagoPereira001/UBI_ES-TF/releases/tag/v1.0.0). Ver [Versões](wiki/06-codigo/git.md#versões).

## Avaliação

| Parte | Peso |
|---|---|
| C1, aplicação do Scrum | 15% |
| C2, participação e apresentações orais | 40% |
| C3, princípios de engenharia de software | 45% |
