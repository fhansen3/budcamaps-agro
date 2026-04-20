@echo off
echo ========================================
echo   Instalando Google Maps Scraper
echo ========================================
echo.

echo [1/3] Verificando Python...
python --version
if errorlevel 1 (
    echo ERROR: Python no esta instalado
    echo Por favor instala Python desde https://www.python.org/
    pause
    exit /b 1
)

echo.
echo [2/3] Instalando dependencias...
pip install -r requirements.txt

echo.
echo [3/3] Configurando archivo .env...
if not exist .env (
    copy env_example.txt .env
    echo Archivo .env creado. Por favor editalo y agrega tu API key.
) else (
    echo Archivo .env ya existe.
)

echo.
echo ========================================
echo   Instalacion completada!
echo ========================================
echo.
echo Proximos pasos:
echo 1. Edita el archivo .env y agrega tu GOOGLE_MAPS_API_KEY
echo 2. Ejecuta: python google_maps_scraper.py
echo.
pause


