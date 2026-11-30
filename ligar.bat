@echo off
REM Um comando no Windows: sobe o Docker Desktop (se preciso), o projeto e a IA local (Ollama + Gemma 4).
REM Uso (PowerShell ou cmd, na pasta do projeto):
REM   .\ligar.bat
REM   .\ligar.bat --sem-ia
REM   .\ligar.bat --parar
REM No macOS/Linux usa-se ./ligar.sh

setlocal EnableExtensions
cd /d "%~dp0"

set "SEM_IA=0"
set "PARAR=0"

:parse
if "%~1"=="" goto parsed
if /i "%~1"=="--sem-ia" set "SEM_IA=1" & shift & goto parse
if /i "%~1"=="--parar" set "PARAR=1" & shift & goto parse
if /i "%~1"=="-h" goto help
if /i "%~1"=="--help" goto help
echo Opcao desconhecida: %~1 (usa --help)
exit /b 1

:help
echo Uso: ligar.bat [--sem-ia] [--parar]
exit /b 0

:parsed
call :esperar_docker
if errorlevel 1 exit /b 1

if "%PARAR%"=="1" (
  echo A parar os contentores...
  docker compose -f docker-compose.yml -f docker-compose.ia.yml down
  exit /b 0
)

REM Abre o browser quando o front-end responder (em paralelo com o compose).
start /b powershell -NoProfile -ExecutionPolicy Bypass -Command "for ($i=0; $i -lt 90; $i++) { try { Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5173/ -TimeoutSec 2 | Out-Null; Start-Process 'http://localhost:5173'; exit 0 } catch {} ; Start-Sleep -Seconds 2 }"

if "%SEM_IA%"=="1" (
  echo A subir a app (sem Ollama^)...
  echo Front-end: http://localhost:5173  ^|  API: http://localhost:8000/api/
  docker compose up --build
  exit /b %ERRORLEVEL%
)

echo A subir a app + IA local (Ollama + Gemma 4^)...
echo Na primeira vez o modelo pode demorar (cerca de 10 GB^).
echo Front-end: http://localhost:5173  ^|  API: http://localhost:8000/api/
docker compose -f docker-compose.yml -f docker-compose.ia.yml up --build
exit /b %ERRORLEVEL%

:esperar_docker
docker info >nul 2>&1
if not errorlevel 1 exit /b 0

echo A abrir o Docker Desktop...
if exist "%ProgramFiles%\Docker\Docker\Docker Desktop.exe" (
  start "" "%ProgramFiles%\Docker\Docker\Docker Desktop.exe"
) else if exist "%LocalAppData%\Docker\Docker Desktop.exe" (
  start "" "%LocalAppData%\Docker\Docker Desktop.exe"
) else (
  echo Nao encontrei o Docker Desktop. Abre-o a mao e volta a correr ligar.bat.
  exit /b 1
)

echo A espera que o Docker fique pronto...
for /l %%i in (1,1,60) do (
  docker info >nul 2>&1
  if not errorlevel 1 (
    echo Docker pronto.
    exit /b 0
  )
  timeout /t 2 /nobreak >nul
)

echo O Docker nao ficou pronto a tempo. Abre o Docker Desktop e tenta outra vez.
exit /b 1
