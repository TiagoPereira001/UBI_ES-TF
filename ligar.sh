#!/usr/bin/env bash
# macOS / Linux: sobe o Docker Desktop (se preciso), o projeto e a IA local (Ollama + Gemma 4).
# No Windows usa-se ligar.bat (mesmo comportamento).
# Uso:
#   ./ligar.sh           # app + IA automática
#   ./ligar.sh --sem-ia  # só app (regra local; ou LM Studio / chave no .env)
#   ./ligar.sh --parar   # para os contentores

set -euo pipefail

cd "$(dirname "$0")"

SEM_IA=0
PARAR=0
for arg in "$@"; do
  case "$arg" in
    --sem-ia) SEM_IA=1 ;;
    --parar) PARAR=1 ;;
    -h|--help)
      echo "Uso: ./ligar.sh [--sem-ia] [--parar]"
      exit 0
      ;;
    *)
      echo "Opção desconhecida: $arg (usa --help)" >&2
      exit 1
      ;;
  esac
done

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

abrir_browser() {
  # Espera o front-end responder e abre o browser (não bloqueia o compose).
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
  exit 0
fi

abrir_browser

if [[ "$SEM_IA" -eq 1 ]]; then
  echo "A subir a app (sem Ollama)..."
  echo "Front-end: http://localhost:5173  |  API: http://localhost:8000/api/"
  exec docker compose up --build
fi

echo "A subir a app + IA local (Ollama + Gemma 4)..."
echo "Na primeira vez o modelo pode demorar (cerca de 10 GB)."
echo "Front-end: http://localhost:5173  |  API: http://localhost:8000/api/"
exec docker compose -f docker-compose.yml -f docker-compose.ia.yml up --build
