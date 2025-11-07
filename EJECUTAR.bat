@echo off
:: 🚀 EJECUTOR BATCH - PLATAFORMA BIENESTAR MENTAL CESDE
:: ==================================================
:: Script de Windows para inicializar la plataforma
:: Uso: Doble clic en este archivo o ejecutar desde CMD

echo.
echo 🚀 PLATAFORMA BIENESTAR MENTAL - CESDE
echo ==================================================
echo 📊 Sistema Web de Evaluación Psicológica
echo 🎓 Proyecto Académico - Desarrollo de Software  
echo ==================================================
echo.

:: Verificar Python
echo 🐍 Verificando Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python no está instalado o no está en PATH
    echo 💡 Instalar Python desde: https://python.org
    pause
    exit /b 1
)
echo ✅ Python detectado

:: Instalar dependencias si no existen
echo 📦 Verificando dependencias...
python -c "import pandas, matplotlib, seaborn, numpy" >nul 2>&1
if errorlevel 1 (
    echo 📥 Instalando librerías necesarias...
    pip install pandas matplotlib seaborn numpy
    if errorlevel 1 (
        echo ❌ Error al instalar dependencias
        pause
        exit /b 1
    )
)
echo ✅ Dependencias verificadas

:: Crear directorios necesarios
echo 📁 Verificando estructura...
if not exist "datos" mkdir datos
if not exist "datos\procesados" mkdir datos\procesados
if not exist "frontend\static" mkdir frontend\static
echo ✅ Estructura verificada

:: Generar datos de ejemplo
echo 📊 Generando datos de ejemplo...
python generar_datos_graficos.py
if errorlevel 1 (
    echo ⚠️ Error al generar datos, continuando...
)

:: Iniciar backend Flask en segundo plano
echo 🚀 Iniciando backend Flask...
start "BACKEND" cmd /c "cd /d %~dp0 && ..\.venv\Scripts\python.exe backend_server.py"
timeout /t 3 >nul

:: Iniciar servidor web frontend
echo 🌐 Iniciando servidor web frontend...
cd frontend
start "FRONTEND" http://localhost:9000/index.html
python -m http.server 9000

:: Si el servidor se detiene, mostrar mensaje
echo.
echo ✅ Servidor detenido
echo 👋 ¡Gracias por usar la Plataforma de Bienestar Mental!
pause