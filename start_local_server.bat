@echo off
setlocal

cd /d "%~dp0"

set PYTHON_EXE=E:\deep_learning\Anaconda3\python.exe

if not exist "%PYTHON_EXE%" (
    echo [ERROR] Python not found: %PYTHON_EXE%
    echo Update PYTHON_EXE in start_local_server.bat to your Django Python path.
    pause
    exit /b 1
)

echo [1/3] Checking Django project...
"%PYTHON_EXE%" manage.py check
if errorlevel 1 (
    echo.
    echo [ERROR] Django project check failed.
    pause
    exit /b 1
)

echo.
echo [2/3] Applying database migrations...
"%PYTHON_EXE%" manage.py migrate
if errorlevel 1 (
    echo.
    echo [ERROR] Database migration failed.
    pause
    exit /b 1
)

echo.
echo [3/3] Starting local server...
echo.
echo Open this URL in your browser:
echo http://127.0.0.1:8000/
echo.
echo Keep this window open while using the website.
echo Press Ctrl+C to stop the server.
echo.

"%PYTHON_EXE%" manage.py runserver 127.0.0.1:8000 --noreload

echo.
echo Server stopped.
pause
