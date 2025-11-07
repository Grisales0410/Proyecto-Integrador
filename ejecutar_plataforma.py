#!/usr/bin/env python3
"""
🚀 EJECUTOR AUTOMÁTICO - PLATAFORMA BIENESTAR MENTAL CESDE
==========================================================

Script automatizado para inicializar y ejecutar la plataforma web
de evaluación de bienestar mental para estudiantes del CESDE.

Uso:
    python ejecutar_plataforma.py

Funciones:
    - Verificar dependencias
    - Generar datos de ejemplo
    - Iniciar servidor web
    - Abrir navegador automáticamente
"""

import os
import sys
import subprocess
import webbrowser
import time
from pathlib import Path

def imprimir_banner():
    """Mostrar banner de inicio"""
    print("🚀 PLATAFORMA BIENESTAR MENTAL - CESDE")
    print("=" * 50)
    print("📊 Sistema Web de Evaluación Psicológica")
    print("🎓 Proyecto Académico - Desarrollo de Software")
    print("=" * 50)
    print()

def verificar_python():
    """Verificar versión de Python"""
    print("🐍 Verificando Python...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Error: Se requiere Python 3.8 o superior")
        print(f"   Versión actual: {version.major}.{version.minor}")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
    return True

def verificar_dependencias():
    """Verificar que las librerías estén instaladas"""
    print("📦 Verificando dependencias...")
    
    librerias = {
        'pandas': 'Análisis de datos',
        'matplotlib': 'Gráficos base', 
        'seaborn': 'Visualizaciones estadísticas',
        'numpy': 'Cálculos numéricos'
    }
    
    faltantes = []
    
    for lib, desc in librerias.items():
        try:
            __import__(lib)
            print(f"✅ {lib}: {desc}")
        except ImportError:
            print(f"❌ {lib}: NO INSTALADO")
            faltantes.append(lib)
    
    if faltantes:
        print("\\n🚨 Librerías faltantes detectadas")
        print("📥 Instalando automáticamente...")
        
        try:
            subprocess.check_call([
                sys.executable, "-m", "pip", "install", 
                *faltantes, "--quiet"
            ])
            print("✅ Dependencias instaladas exitosamente")
        except subprocess.CalledProcessError:
            print("❌ Error al instalar dependencias")
            print("💡 Ejecutar manualmente: pip install pandas matplotlib seaborn numpy")
            return False
    
    return True

def verificar_estructura():
    """Verificar que la estructura de archivos sea correcta"""
    print("📁 Verificando estructura del proyecto...")
    
    archivos_requeridos = [
        "generar_datos_graficos.py",
        "procesador_formularios.py", 
        "frontend/index.html",
        "frontend/dashboard.html",
        "frontend/analisis.html",
        "frontend/registro.html",
        "frontend/encuesta.html"
    ]
    
    directorios_requeridos = [
        "datos",
        "frontend",
        "frontend/static"
    ]
    
    # Verificar directorios
    for directorio in directorios_requeridos:
        if not os.path.exists(directorio):
            print(f"📂 Creando directorio: {directorio}")
            os.makedirs(directorio, exist_ok=True)
        else:
            print(f"✅ {directorio}/")
    
    # Verificar archivos
    faltantes = []
    for archivo in archivos_requeridos:
        if os.path.exists(archivo):
            print(f"✅ {archivo}")
        else:
            print(f"❌ {archivo} - FALTANTE")
            faltantes.append(archivo)
    
    if faltantes:
        print("🚨 Archivos críticos faltantes:")
        for archivo in faltantes:
            print(f"   • {archivo}")
        return False
    
    return True

def generar_datos():
    """Generar datos de ejemplo"""
    print("📊 Generando datos de ejemplo...")
    
    try:
        resultado = subprocess.run([
            sys.executable, "generar_datos_graficos.py"
        ], capture_output=True, text=True, timeout=60)
        
        if resultado.returncode == 0:
            print("✅ Datos generados exitosamente")
            # Mostrar estadísticas básicas
            if os.path.exists("datos/procesados"):
                archivos = os.listdir("datos/procesados")
                print(f"📄 Archivos CSV: {len([f for f in archivos if f.endswith('.csv')])}")
            return True
        else:
            print("❌ Error al generar datos")
            print(resultado.stderr)
            return False
            
    except subprocess.TimeoutExpired:
        print("❌ Timeout al generar datos")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def iniciar_servidor(puerto=9000):
    """Iniciar servidor web"""
    print(f"🌐 Iniciando servidor web en puerto {puerto}...")
    
    # Cambiar al directorio frontend
    frontend_dir = Path("frontend")
    if not frontend_dir.exists():
        print("❌ Directorio frontend no encontrado")
        return None
    
    try:
        # Verificar que el puerto esté disponible
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        resultado = sock.connect_ex(('localhost', puerto))
        sock.close()
        
        if resultado == 0:
            print(f"⚠️ Puerto {puerto} ocupado, intentando {puerto + 1}")
            puerto += 1
        
        # Iniciar servidor
        proceso = subprocess.Popen([
            sys.executable, "-m", "http.server", str(puerto)
        ], cwd=frontend_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Esperar un momento para que el servidor inicie
        time.sleep(2)
        
        # Verificar que el servidor esté corriendo
        if proceso.poll() is None:
            print(f"✅ Servidor web iniciado en puerto {puerto}")
            return proceso, puerto
        else:
            print("❌ Error al iniciar servidor")
            return None
            
    except Exception as e:
        print(f"❌ Error al iniciar servidor: {e}")
        return None

def abrir_navegador(puerto):
    """Abrir navegador web automáticamente"""
    print("🌐 Abriendo navegador web...")
    
    urls = [
        f"http://localhost:{puerto}",
        f"http://localhost:{puerto}/index.html"
    ]
    
    for url in urls:
        try:
            webbrowser.open(url)
            print(f"✅ Navegador abierto: {url}")
            return True
        except Exception:
            continue
    
    print("⚠️ No se pudo abrir navegador automáticamente")
    print(f"💡 Abrir manualmente: http://localhost:{puerto}")
    return False

def mostrar_urls(puerto):
    """Mostrar todas las URLs disponibles"""
    print("\\n🔗 URLs DE ACCESO:")
    print("=" * 30)
    
    paginas = [
        ("🏠 Principal", f"http://localhost:{puerto}"),
        ("👤 Registro", f"http://localhost:{puerto}/registro.html"),
        ("📝 Encuesta", f"http://localhost:{puerto}/encuesta.html"), 
        ("📊 Dashboard", f"http://localhost:{puerto}/dashboard.html"),
        ("📈 Análisis", f"http://localhost:{puerto}/analisis.html")
    ]
    
    for nombre, url in paginas:
        print(f"{nombre:<15} {url}")
    
    print("=" * 30)

def mostrar_instrucciones():
    """Mostrar instrucciones de uso"""
    print("\\n📋 INSTRUCCIONES DE USO:")
    print("1. 👤 Registrar estudiantes en la página de Registro")
    print("2. 📝 Completar evaluaciones en la página de Encuesta")
    print("3. 📊 Revisar estadísticas en el Dashboard")
    print("4. 📈 Analizar gráficos en la página de Análisis")
    print("\\n⏹️  Para detener: Presionar Ctrl+C en esta ventana")

def main():
    """Función principal"""
    imprimir_banner()
    
    # Verificaciones previas
    if not verificar_python():
        sys.exit(1)
    
    if not verificar_dependencias():
        sys.exit(1)
    
    if not verificar_estructura():
        sys.exit(1)
    
    # Generar datos de ejemplo
    if not generar_datos():
        print("⚠️ Continuando sin datos de ejemplo...")

    # Generar gráficos radar para todos los pacientes existentes
    try:
        from procesador_formularios import SistemaProcesadorWeb
        sistema = SistemaProcesadorWeb()
        sistema.generar_todos_los_graficos_radar()
    except Exception as e:
        print(f"⚠️ No se pudieron generar los gráficos radar automáticamente: {e}")
    
    # Iniciar servidor
    resultado_servidor = iniciar_servidor()
    if not resultado_servidor:
        print("❌ No se pudo iniciar el servidor web")
        sys.exit(1)
    
    proceso, puerto = resultado_servidor
    
    # Mostrar información
    mostrar_urls(puerto)
    mostrar_instrucciones()
    
    # Abrir navegador
    abrir_navegador(puerto)
    
    print("\\n🎉 ¡PLATAFORMA INICIADA EXITOSAMENTE!")
    print("🔄 El servidor está ejecutándose...")
    
    try:
        # Mantener el script ejecutándose
        proceso.wait()
    except KeyboardInterrupt:
        print("\\n⏹️ Deteniendo servidor...")
        proceso.terminate()
        print("✅ Servidor detenido")
        print("👋 ¡Gracias por usar la Plataforma de Bienestar Mental!")

if __name__ == "__main__":
    main()