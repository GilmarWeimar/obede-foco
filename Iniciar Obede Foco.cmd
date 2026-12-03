@echo off
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python nao foi encontrado neste computador.
  pause
  exit /b 1
)
python "%~dp0workeye_local.py"
