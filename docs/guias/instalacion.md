# 🔧 Guía de Instalación - Plataforma de Bienestar Mental

## 📋 Requisitos del Sistema

### Requisitos Mínimos

| Componente | Especificación |
|------------|----------------|
| **Sistema Operativo** | Windows 10+, macOS 10.14+, Linux Ubuntu 18.04+ |
| **Python** | 3.8 o superior |
| **RAM** | 4 GB mínimo, 8 GB recomendado |
| **Espacio en Disco** | 2 GB disponible |
| **Conexión a Internet** | Para descargar dependencias |
| **Navegador Web** | Chrome 90+, Firefox 88+, Edge 90+, Safari 14+ |

### Software Requerido

- ✅ **Python 3.8+** - Lenguaje principal
- ✅ **pip** - Gestor de paquetes Python (incluido con Python)
- ✅ **Git** (opcional) - Para clonar el repositorio

## 📥 Descarga e Instalación

### Método 1: Descarga Directa

1. **Descargar el archivo del proyecto**
   ```
   plataforma-bienestar-mental.zip
   ```

2. **Extraer en la ubicación deseada**
   ```
   C:\Proyectos\plataforma-bienestar-mental\
   ```

### Método 2: Clonación con Git (si está disponible)

```bash
git clone [URL_DEL_REPOSITORIO]
cd plataforma-bienestar-mental
```

## 🐍 Configuración de Python

### Verificar Instalación de Python

```bash
# Verificar versión de Python
python --version
# o
python3 --version

# Verificar pip
pip --version
# o  
pip3 --version
```

**Salida esperada:**
```
Python 3.8.10 (o superior)
pip 21.0.1 (o superior)
```

### Instalación de Python (si es necesario)

#### Windows
1. Descargar desde [python.org](https://python.org/downloads/)
2. Ejecutar instalador
3. **IMPORTANTE**: Marcar "Add Python to PATH"
4. Verificar instalación

#### macOS
```bash
# Usando Homebrew
brew install python3

# Verificar
python3 --version
```

#### Linux (Ubuntu/Debian)
```bash
# Actualizar repositorios
sudo apt update

# Instalar Python 3 y pip
sudo apt install python3 python3-pip

# Verificar
python3 --version
pip3 --version
```

## 📦 Instalación de Dependencias

### Navegar al Directorio del Proyecto

```bash
cd "C:\Users\[TU_USUARIO]\OneDrive - Seguros Suramericana, S.A\Escritorio\Proyecto cesde\plataforma-bienestar-mental"
```

### Instalar Librerías Requeridas

```bash
# Instalar dependencias principales
pip install pandas matplotlib seaborn numpy

# Verificar instalación
python -c "import pandas, matplotlib, seaborn, numpy; print('✅ Todas las librerías instaladas correctamente')"
```

### Instalación Detallada por Librería

#### Pandas
```bash
pip install pandas
```

#### Matplotlib
```bash
pip install matplotlib
```

#### Seaborn
```bash
pip install seaborn
```

#### NumPy
```bash
pip install numpy
```

### Verificación de Dependencias

Crear un archivo `verificar_instalacion.py`:

```python
#!/usr/bin/env python3
"""
Script de verificación de instalación
"""

import sys

def verificar_libreria(nombre, paquete=None):
    if paquete is None:
        paquete = nombre
    
    try:
        __import__(paquete)
        print(f"✅ {nombre}: Instalado correctamente")
        return True
    except ImportError:
        print(f"❌ {nombre}: NO instalado")
        return False

def main():
    print("🔍 Verificando instalación de dependencias...\n")
    
    librerias = [
        ("Pandas", "pandas"),
        ("NumPy", "numpy"),
        ("Matplotlib", "matplotlib"),
        ("Seaborn", "seaborn")
    ]
    
    todas_instaladas = True
    
    for nombre, paquete in librerias:
        if not verificar_libreria(nombre, paquete):
            todas_instaladas = False
    
    print("\n" + "="*50)
    
    if todas_instaladas:
        print("🎉 ¡Todas las dependencias están instaladas correctamente!")
        print("✅ El sistema está listo para usar.")
    else:
        print("⚠️ Algunas dependencias faltan.")
        print("📋 Ejecuta: pip install pandas matplotlib seaborn numpy")
    
    print(f"🐍 Python: {sys.version}")

if __name__ == "__main__":
    main()
```

Ejecutar verificación:

```bash
python verificar_instalacion.py
```

## 🗂️ Estructura de Directorios

Después de la instalación, verificar que existe la siguiente estructura:

```
plataforma-bienestar-mental/
├── 📂 datos/                          # Se crea automáticamente
│   ├── pacientes/                     # Registros individuales
│   ├── encuestas/                     # Evaluaciones
│   └── procesados/                    # Datos consolidados
├── 📂 frontend/                       # ✅ Debe existir
│   ├── static/                        # Se crea automáticamente
│   ├── index.html                     # ✅ Debe existir
│   ├── dashboard.html                 # ✅ Debe existir
│   ├── analisis.html                  # ✅ Debe existir
│   ├── registro.html                  # ✅ Debe existir
│   └── encuesta.html                  # ✅ Debe existir
├── 📂 docs/                           # ✅ Debe existir
├── 🐍 generar_datos_graficos.py       # ✅ Debe existir
├── 🐍 procesador_formularios.py       # ✅ Debe existir
├── 🐍 demo_web_completo.py            # ✅ Debe existir
└── 📋 README_NUEVO.md                 # ✅ Debe existir
```

## 🚀 Configuración Inicial

### 1. Generar Datos de Ejemplo

```bash
# Generar datos de ejemplo y gráficos
python generar_datos_graficos.py
```

**Salida esperada:**
```
🚀 Iniciando generación completa de datos y visualizaciones
============================================================
📊 Generando datos de ejemplo...
✅ Generados 20 pacientes y 56 encuestas

📈 Generando visualizaciones...
✅ Generación completa terminada:
   📊 5 gráficos generados
   👥 20 pacientes registrados
   📝 56 encuestas procesadas
```

### 2. Verificar Archivos Generados

```bash
# Verificar estructura de datos
ls datos/

# Verificar gráficos generados
ls frontend/static/charts/
```

### 3. Probar el Sistema

```bash
# Ejecutar demo completo
python demo_web_completo.py
```

## 🌐 Configuración del Servidor Web

### Iniciar Servidor HTTP

```bash
# Opción 1: Servidor simple de Python
python -m http.server 8000 --directory frontend

# Opción 2: Especificar puerto diferente
python -m http.server 8080 --directory frontend
```

### Verificar Funcionamiento

1. **Abrir navegador web**
2. **Navegar a**: http://localhost:8000/index.html
3. **Verificar que carga correctamente**

### URLs de Prueba

- 🏠 http://localhost:8000/index.html
- 📊 http://localhost:8000/dashboard.html
- 📈 http://localhost:8000/analisis.html
- 👤 http://localhost:8000/registro.html
- 📝 http://localhost:8000/encuesta.html

## 🛠️ Solución de Problemas

### Problema: Python no reconocido

**Síntomas:**
```
'python' is not recognized as an internal or external command
```

**Solución:**
1. Verificar que Python esté instalado
2. Agregar Python al PATH del sistema
3. Usar `python3` en lugar de `python`

### Problema: Pip no encontrado

**Síntomas:**
```
'pip' is not recognized as an internal or external command
```

**Solución:**
```bash
# Windows
python -m pip install --upgrade pip

# Linux/macOS
python3 -m pip install --upgrade pip
```

### Problema: Error de importación de librerías

**Síntomas:**
```
ModuleNotFoundError: No module named 'pandas'
```

**Solución:**
```bash
# Reinstalar la librería específica
pip install --upgrade pandas

# Instalar todas las dependencias de nuevo
pip install pandas matplotlib seaborn numpy
```

### Problema: Puerto 8000 ocupado

**Síntomas:**
```
OSError: [Errno 98] Address already in use
```

**Solución:**
```bash
# Usar puerto diferente
python -m http.server 8080 --directory frontend

# O encontrar y terminar proceso que usa el puerto
# Windows
netstat -ano | findstr :8000
taskkill /PID [PID_NUMBER] /F

# Linux/macOS
lsof -ti:8000 | xargs kill -9
```

### Problema: Gráficos no se muestran

**Solución:**
1. Verificar que se ejecutó `generar_datos_graficos.py`
2. Verificar que existe `frontend/static/charts/`
3. Regenerar gráficos:
   ```bash
   python procesador_formularios.py graficos
   ```

### Problema: Permisos de escritura

**Síntomas:**
```
PermissionError: [Errno 13] Permission denied
```

**Solución:**
```bash
# Verificar permisos del directorio
# Ejecutar como administrador si es necesario
# O cambiar permisos del directorio
```

## ✅ Lista de Verificación Post-Instalación

- [ ] Python 3.8+ instalado y funcionando
- [ ] Todas las librerías instaladas (pandas, matplotlib, seaborn, numpy)
- [ ] Estructura de directorios correcta
- [ ] Datos de ejemplo generados
- [ ] Gráficos creados en `frontend/static/charts/`
- [ ] Servidor web iniciado
- [ ] Páginas web accesibles desde navegador
- [ ] Formularios funcionando correctamente

## 📞 Soporte de Instalación

Si encuentras problemas durante la instalación:

1. **Revisar esta guía** en detalle
2. **Verificar requisitos** del sistema
3. **Consultar logs** de error específicos
4. **Contactar soporte técnico** del CESDE

### Información para Soporte

Al contactar soporte, incluir:

- Sistema operativo y versión
- Versión de Python (`python --version`)
- Mensaje de error completo
- Pasos realizados antes del error

---

**📧 Soporte Técnico**: soporte.bienestar@cesde.edu.co

**⏰ Tiempo de Instalación Estimado**: 15-30 minutos