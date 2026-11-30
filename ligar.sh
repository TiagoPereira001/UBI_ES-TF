#!/usr/bin/env bash
# macOS / Linux: sobe o Docker Desktop (se preciso) e a app.
# Por omissão a IA fica FORA do Docker (LM Studio no computador — mais rápido no Mac).
# No Windows usa-se ligar.bat (mesmo comportamento).
# Uso:
#   ./ligar.sh              # app + LM Studio no host (recomendado)
#   ./ligar.sh --ia-docker  # app + Ollama/Gemma dentro do Docker
#   ./ligar.sh --sem-ia     # só a app (regra local; ou chave no .env)
#   ./ligar.sh --parar      # para contentores e o servidor do LM Studio

set -euo pipefail

cd "$(dirname "$0")"

MODO="host" # host | docker | sem
PARAR=0
for arg in "$@"; do
  case "$arg" in
    --ia-docker) MODO="docker" ;;
    --sem-ia) MODO="sem" ;;
    --parar) PARAR=1 ;;
    -h|--help)
      echo "Uso: ./ligar.sh [--ia-docker|--sem-ia|--parar]"
      echo "  (omissão)     app no Docker + IA no LM Studio (fora do Docker)"
      echo "  --ia-docker   app + Ollama dentro do Docker"
      echo "  --sem-ia      só a app"
      echo "  --parar       para contentores e o servidor do LM Studio"
      exit 0
      ;;
    *)
      echo "Opção desconhecida: $arg (usa --help)" >&2
      exit 1
      ;;
  esac
done

encontrar_lms() {
  if [[ -x "${HOME}/.lmstudio/bin/lms" ]]; then
    echo "${HOME}/.lmstudio/bin/lms"
  elif command -v lms >/dev/null 2>&1; then
    command -v lms
  else
    echo ""
  fi
}

esperar_docker() {
  if docker info >/dev/null 2>&1; then
    return 0
  fi

  echo "A abrir o Docker Desktop..."
  if [[ "$(uname -s)" == "Darwin" ]]; then
    open -a Docker
  elif command -v systemctl >/dev/null 2>&1; then
    sudo systemctl start docker
  else
    echo "Abre o Docker à mão e volta a correr ./ligar.sh" >&2
    exit 1
  fi

  echo "À espera que o Docker fique pronto..."
  for _ in $(seq 1 60); do
    if docker info >/dev/null 2>&1; then
      echo "Docker pronto."
      return 0
    fi
    sleep 2
  done
  echo "O Docker não ficou pronto a tempo. Abre o Docker Desktop e tenta outra vez." >&2
  exit 1
}

ligar_lmstudio() {
  local lms
  lms="$(encontrar_lms)"
  if [[ -z "$lms" ]]; then
    echo "LM Studio (lms) não encontrado. Instala em https://lmstudio.ai" >&2
    echo "ou usa: ./ligar.sh --ia-docker   (IA dentro do Docker)" >&2
    echo "ou:     ./ligar.sh --sem-ia      (só a app, regra local)" >&2
    exit 1
  fi

  if [[ "$(uname -s)" == "Darwin" ]]; then
    open -a "LM Studio" >/dev/null 2>&1 || true
  fi

  echo "A ligar o servidor do LM Studio em 127.0.0.1:1234..."
  "$lms" server start --port 1234 --bind 127.0.0.1 >/dev/null

  for _ in $(seq 1 30); do
    if curl -sf -o /dev/null http://127.0.0.1:1234/v1/models; then
      break
    fi
    sleep 1
  done
  if ! curl -sf -o /dev/null http://127.0.0.1:1234/v1/models; then
    echo "O servidor do LM Studio não respondeu a tempo." >&2
    exit 1
  fi

  echo "A carregar google/gemma-4-e4b (primeira vez pode demorar)..."
  "$lms" load google/gemma-4-e4b -y >/dev/null
  echo "LM Studio pronto (IA fora do Docker)."
}

parar_lmstudio() {
  local lms
  lms="$(encontrar_lms)"
  if [[ -n "$lms" ]]; then
    "$lms" server stop >/dev/null 2>&1 || true
  fi
}

abrir_browser() {
  (
    for _ in $(seq 1 90); do
      if curl -sf -o /dev/null http://127.0.0.1:5173/; then
        if [[ "$(uname -s)" == "Darwin" ]]; then
          open "http://localhost:5173"
        elif command -v xdg-open >/dev/null 2>&1; then
          xdg-open "http://localhost:5173" >/dev/null 2>&1 || true
        fi
        return 0
      fi
      sleep 2
    done
  ) &
}

esperar_docker

if [[ "$PARAR" -eq 1 ]]; then
  echo "A parar os contentores..."
  docker compose -f docker-compose.yml -f docker-compose.ia.yml down
  echo "A parar o servidor do LM Studio..."
  parar_lmstudio
  exit 0
fi

abrir_browser

echo "Front-end: http://localhost:5173  |  API: http://localhost:8000/api/"

case "$MODO" in
  docker)
    echo "A subir a app + IA no Docker (Ollama + Gemma 4)..."
    echo "Na primeira vez o modelo pode demorar (cerca de 10 GB)."
    exec docker compose -f docker-compose.yml -f docker-compose.ia.yml up --build
    ;;
  sem)
    echo "A subir só a app (sem ligar IA local)..."
    exec docker compose up --build
    ;;
  host)
    ligar_lmstudio
    export LMSTUDIO_URL="${LMSTUDIO_URL:-http://host.docker.internal:1234}"
    export LMSTUDIO_MODELO="${LMSTUDIO_MODELO:-google/gemma-4-e4b}"
    echo "A subir a app (IA = LM Studio no computador)..."
    exec docker compose up --build
    ;;
esac
