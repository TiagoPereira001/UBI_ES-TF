@echo off
REM Windows: sobe o Docker Desktop (se preciso) e a app.
REM Por omissao a IA fica FORA do Docker (LM Studio no computador).
REM No macOS/Linux usa-se ./ligar.sh (mesmo comportamento).
REM Uso:
REM   .\ligar.bat
REM   .\ligar.bat --ia-docker
REM   .\ligar.bat --sem-ia
REM   .\ligar.bat --parar

setlocal EnableExtensions
cd /d "%~dp0"

set "MODO=host"
set "PARAR=0"
set "LMS="

:parse
if "%~1"=="" goto parsed
if /i "%~1"=="--ia-docker" set "MODO=docker" & shift & goto parse
if /i "%~1"=="--sem-ia" set "MODO=sem" & shift & goto parse
if /i "%~1"=="--parar" set "PARAR=1" & shift & goto parse
if /i "%~1"=="-h" goto help
if /i "%~1"=="--help" goto help
echo Opcao desconhecida: %~1 (usa --help)
exit /b 1

:help
echo Uso: ligar.bat [--ia-docker^|--sem-ia^|--parar]
echo   (omissao)     app no Docker + IA no LM Studio (fora do Docker)
echo   --ia-docker   app + Ollama dentro do Docker
echo   --sem-ia      so a app
echo   --parar       para contentores e o servidor do LM Studio
exit /b 0

:parsed
if exist "%USERPROFILE%\.lmstudio\bin\lms.exe" set "LMS=%USERPROFILE%\.lmstudio\bin\lms.exe"
if not defined LMS if exist "%USERPROFILE%\.lmstudio\bin\lms" set "LMS=%USERPROFILE%\.lmstudio\bin\lms"

call :esperar_docker
if errorlevel 1 exit /b 1

if "%PARAR%"=="1" (
  echo A parar os contentores...
  docker compose -f docker-compose.yml -f docker-compose.ia.yml down
  echo A parar o servidor do LM Studio...
  if defined LMS "%LMS%" server stop >nul 2>&1
  exit /b 0
)

start /b powershell -NoProfile -ExecutionPolicy Bypass -Command "for ($i=0; $i -lt 90; $i++) { try { Invoke-WebRequest -UseBasicParsing http://127.0.0.1:5173/ -TimeoutSec 2 | Out-Null; Start-Process 'http://localhost:5173'; exit 0 } catch {} ; Start-Sleep -Seconds 2 }"

echo Front-end: http://localhost:5173  ^|  API: http://localhost:8000/api/

if "%MODO%"=="docker" (
  echo A subir a app + IA no Docker (Ollama + Gemma 4^)...
  echo Na primeira vez o modelo pode demorar (cerca de 10 GB^).
  docker compose -f docker-compose.yml -f docker-compose.ia.yml up --build
  exit /b %ERRORLEVEL%
)

if "%MODO%"=="sem" (
  echo A subir so a app (sem ligar IA local^)...
  docker compose up --build
  exit /b %ERRORLEVEL%
)

call :ligar_lmstudio
if errorlevel 1 exit /b 1
if not defined LMSTUDIO_URL set "LMSTUDIO_URL=http://host.docker.internal:1234"
if not defined LMSTUDIO_MODELO set "LMSTUDIO_MODELO=google/gemma-4-e4b"
echo A subir a app (IA = LM Studio no computador^)...
docker compose up --build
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

:ligar_lmstudio
if not defined LMS (
  echo LM Studio (lms) nao encontrado. Instala em https://lmstudio.ai
  echo ou usa: ligar.bat --ia-docker
  echo ou:     ligar.bat --sem-ia
  exit /b 1
)

if exist "%LocalAppData%\LM Studio\LM Studio.exe" start "" "%LocalAppData%\LM Studio\LM Studio.exe"
if exist "%ProgramFiles%\LM Studio\LM Studio.exe" start "" "%ProgramFiles%\LM Studio\LM Studio.exe"

echo A ligar o servidor do LM Studio em 127.0.0.1:1234...
"%LMS%" server start --port 1234 --bind 127.0.0.1 >nul
if errorlevel 1 (
  echo Falha ao iniciar o servidor do LM Studio.
  exit /b 1
)

for /l %%i in (1,1,30) do (
  powershell -NoProfile -Command "try { Invoke-WebRequest -UseBasicParsing http://127.0.0.1:1234/v1/models -TimeoutSec 2 | Out-Null; exit 0 } catch { exit 1 }" >nul 2>&1
  if not errorlevel 1 goto lmstudio_ok
  timeout /t 1 /nobreak >nul
)
echo O servidor do LM Studio nao respondeu a tempo.
exit /b 1

:lmstudio_ok
echo A carregar google/gemma-4-e4b (primeira vez pode demorar^)...
"%LMS%" load google/gemma-4-e4b -y >nul
if errorlevel 1 (
  echo Falha ao carregar o modelo no LM Studio.
  exit /b 1
)
echo LM Studio pronto (IA fora do Docker^).
exit /b 0
