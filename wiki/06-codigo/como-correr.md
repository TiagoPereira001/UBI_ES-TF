# Como correr o projeto

[Índice](../README.md) · [← Estados e atividades](../05-modelacao/estados-e-atividades.md) · [Estrutura do código →](estrutura.md)

## Comando principal

Na pasta do repositório:

| Sistema | Comando |
|---|---|
| macOS / Linux | `./ligar.sh` |
| Windows | `ligar.bat` |

Abre o Docker Desktop se for preciso, sobe a app, liga a IA no **LM Studio (fora do Docker)** e abre o browser em http://localhost:5173. É preciso ter o [LM Studio](https://lmstudio.ai) instalado com o modelo `google/gemma-4-e4b` (o script arranca o servidor e carrega o modelo).

| Opção | O que faz |
|---|---|
| `(omissão)` | App no Docker + LM Studio no computador (recomendado) |
| `--ia-docker` | App + Ollama/Gemma dentro do Docker |
| `--sem-ia` | Só a app (regra local; ou chave no `.env`) |
| `--parar` | Para contentores e o servidor do LM Studio |

Contentores na mesma rede:

| Contentor | O que é | Endereço |
|---|---|---|
| `db` | PostgreSQL 16 | só dentro da rede do Docker |
| `backend` | Django com a API | http://localhost:8000/api/ |
| `frontend` | React (Vite) | http://localhost:5173 |
| `ollama` | Só com `--ia-docker` | porta 11434 no computador |

Cada contentor chega aos outros pelo nome (`db`, `backend`). Com LM Studio, o back-end fala com o computador em `host.docker.internal:1234`. Ao arrancar, o back-end espera que o PostgreSQL esteja pronto, prepara a base de dados e cria os dados de exemplo. Os dados ficam num volume. O código está montado: ao guardar um ficheiro em `backend/` ou `frontend/`, o servidor recarrega sozinho.

- Parar: `Ctrl+C`, ou `./ligar.sh --parar` / `ligar.bat --parar` noutro terminal.
- Recomeçar do zero (base limpa): `docker compose down -v` e depois o script de arranque outra vez.
- Com `--ia-docker`, a primeira vez descarrega ~10 GB do modelo para o volume `ollama`. Detalhe em [IA no sistema](../04-arquitetura/ia.md).

Com os contentores a correr, noutro terminal:

```bash
docker compose exec backend python manage.py test      # testes do back-end, no PostgreSQL
docker compose exec frontend npm test                  # testes do front-end
docker compose exec backend python manage.py shell     # consola do Django
docker compose exec db psql -U pedidos pedidos         # consola do PostgreSQL
docker compose logs -f backend                         # ver o que o back-end escreve
```

## A versão publicada (sem compilar)

Cada push na `main` com os testes verdes publica duas imagens no GitHub ([EDS-196](https://ubi-team-ebw5rr6y.atlassian.net/browse/EDS-196)), com as etiquetas `latest` e o hash do commit, públicas (não é preciso `docker login`). Com testes vermelhos não se publica nada. O workflow usa só o `GITHUB_TOKEN` que o GitHub cria para cada execução; não há nenhuma chave guardada.

```bash
docker compose -f docker-compose.publicado.yml up
VERSAO=<hash do commit> docker compose -f docker-compose.publicado.yml up    # uma versão certa
```

É para experimentar no próprio computador: as imagens correm os servidores de desenvolvimento do Django e do Vite e trazem as contas de teste. Para pôr isto na internet faltava um servidor de produção (gunicorn e nginx), `DJANGO_DEBUG=0`, uma `DJANGO_SECRET_KEY` própria e tirar os dados de exemplo.

## Sem Docker

Precisas de Python 3.9 ou mais recente e de Node 20 ou mais recente. Sem Docker a base de dados é SQLite (um ficheiro em `backend/`), sem instalar nada.

### Back-end (Django)

```bash
cd backend
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py dados_exemplo
.venv/bin/python manage.py runserver
```

O `dados_exemplo` cria cinco utilizadores de teste com o nome das personas (sofia, marta, ricardo, diogo, helena), um por papel, e cinco pedidos. A palavra-passe de cada um é o nome seguido de 123 (`sofia` / `sofia123`). Cria também o administrador `admin` / `admin123`. São contas de teste, só para desenvolvimento.

A API fica em `http://127.0.0.1:8000/api/` e o painel de administração em `/admin/` (entra-se com `admin` / `admin123`).

### Front-end (React)

Noutro terminal, com o back-end a correr:

```bash
cd frontend
npm install
npm run dev
```

Abre `http://localhost:5173`. O Vite reencaminha `/api` para o Django (ou para o contentor `backend`, no Docker, através de `API_URL`). O Django confia nessa origem para aceitar os pedidos POST (`DJANGO_CSRF_TRUSTED_ORIGINS`).

## Variáveis de ambiente

Os valores sensíveis vêm de variáveis de ambiente. O modelo está em `backend/.env.example`. O `.env` verdadeiro nunca vai para o Git.

## Ver também

- [Estrutura do código](estrutura.md)
- [Testes](testes.md)
