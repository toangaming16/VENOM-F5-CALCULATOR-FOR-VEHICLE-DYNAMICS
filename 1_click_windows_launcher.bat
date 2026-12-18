@echo off
chcp 65001 >nul
setlocal
set "PYTHONUTF8=1"
cd /d "%~dp0"
title Hennessey Venom F5 - 3D Vehicle Dynamics Launcher

echo ======================================================================
echo  Starting Hennessey Venom F5 3D Vehicle Dynamics Simulation...
echo  Dang khoi chay Mo phong 3D Dong luc hoc O to (Python + Auto GLB)...
echo ======================================================================

python --version >nul 2>nul
if not errorlevel 1 goto RUN_PYTHON

py -3 --version >nul 2>nul
if not errorlevel 1 goto RUN_PY

echo [ERROR / LOI] Python is not installed or not in PATH.
echo Vui long cai Python - tick "Add Python to PATH".
pause
exit /b 1

:RUN_PYTHON
python "run_venom_f5.py"
goto CHECK_EXIT

:RUN_PY
py -3 "run_venom_f5.py"
goto CHECK_EXIT

:CHECK_EXIT
if errorlevel 1 (
    echo.
    echo [ERROR / LOI] Simulation exited with code %errorlevel%.
    pause
)