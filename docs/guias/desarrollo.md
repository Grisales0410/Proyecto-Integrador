# 👩‍💻 Guía de Desarrollo - Plataforma de Bienestar Mental

## 🎯 Información para Desarrolladores

Esta guía está dirigida a desarrolladores que deseen extender, modificar o contribuir al desarrollo de la plataforma de bienestar mental.

## 🏗️ Arquitectura del Sistema

### Diseño General

```
┌─────────────────────────────────────────────────────────┐
│                 FRONTEND (HTML/CSS/JS)                 │
├─────────────────────────────────────────────────────────┤
│              Servidor HTTP (Python)                    │
├─────────────────────────────────────────────────────────┤
│            Procesamiento de Datos (Python)             │
├─────────────────────────────────────────────────────────┤
│           Visualización (Matplotlib/Seaborn)           │
├─────────────────────────────────────────────────────────┤
│            Almacenamiento (JSON/CSV)                   │
└─────────────────────────────────────────────────────────┘
```

### Componentes Principales

#### 1. Frontend (HTML5 + Bootstrap)
- **Responsabilidades**: Interfaz de usuario, formularios, navegación
- **Tecnologías**: HTML5, CSS3, Bootstrap 5.1.3, JavaScript vanilla
- **Ubicación**: `frontend/`

#### 2. Backend (Python)
- **Responsabilidades**: Procesamiento de datos, generación de gráficos
- **Tecnologías**: Python 3.8+, pandas, matplotlib, seaborn, numpy
- **Ubicación**: Archivos `.py` en raíz

#### 3. Almacenamiento de Datos
- **Formato**: JSON para registros individuales, CSV para consolidación
- **Ubicación**: `datos/`

## 📁 Estructura Detallada del Proyecto

```
plataforma-bienestar-mental/
├── 📂 datos/                           # Datos de la aplicación
│   ├── 📂 pacientes/                   # JSON individuales de pacientes
│   │   └── paciente_[ID].json
│   ├── 📂 encuestas/                   # JSON individuales de encuestas
│   │   └── encuesta_[ID].json
│   └── 📂 procesados/                  # CSV consolidados
│       ├── pacientes.csv
│       └── encuestas.csv
├── 📂 frontend/                        # Aplicación web
│   ├── 📂 static/                      # Recursos estáticos
│   │   ├── 📂 charts/                  # Gráficos generados
│   │   ├── 📂 css/                     # Estilos personalizados
│   │   └── 📂 js/                      # JavaScript personalizado
│   ├── index.html                     # Página principal
│   ├── registro.html                  # Formulario de registro
│   ├── encuesta.html                  # Formulario de evaluación
│   ├── dashboard.html                 # Panel de control
│   └── analisis.html                  # Análisis y gráficos
├── 📂 docs/                           # Documentación
│   ├── 📂 guias/                      # Guías de usuario y desarrollo
│   ├── 📂 api/                        # Documentación técnica
│   └── 📂 ejemplos/                   # Ejemplos de uso
├── 🐍 generar_datos_graficos.py       # Generador de datos de ejemplo
├── 🐍 procesador_formularios.py       # Procesador principal
├── 🐍 demo_web_completo.py            # Demo y pruebas
└── 📋 README_NUEVO.md                 # Documentación principal
```

## 🔧 Configuración del Entorno de Desarrollo

### 1. Clonar y Configurar

```bash
# Navegar al directorio del proyecto
cd "plataforma-bienestar-mental"

# Verificar Python
python --version

# Instalar dependencias de desarrollo
pip install pandas matplotlib seaborn numpy
```

### 2. Configuración del Editor

#### Visual Studio Code (Recomendado)

**Extensiones recomendadas:**
```json
{
  "recommendations": [
    "ms-python.python",
    "ms-python.autopep8",
    "ms-python.pylint",
    "ms-vscode.vscode-json",
    "bradlc.vscode-tailwindcss"
  ]
}
```

**Configuración workspace (.vscode/settings.json):**
```json
{
  "python.defaultInterpreterPath": "python",
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "python.formatting.provider": "autopep8",
  "files.associations": {
    "*.html": "html",
    "*.css": "css"
  }
}
```

### 3. Variables de Entorno

Crear archivo `.env` (opcional):
```bash
# Configuración de desarrollo
DEBUG=true
PORT=8000
DATA_DIR=datos
FRONTEND_DIR=frontend
```

## 📊 Guía de Desarrollo por Módulos

### Módulo: Generador de Datos (`generar_datos_graficos.py`)

**Propósito**: Generar datos de ejemplo y visualizaciones de prueba.

#### Clase Principal: `GeneradorDatosVisualizaciones`

```python
class GeneradorDatosVisualizaciones:
    def __init__(self):
        """Inicializar generador con configuración base"""
        
    def generar_datos_pacientes(self, num_pacientes=20):
        """Generar datos ficticios de pacientes"""
        
    def generar_datos_encuestas(self, num_encuestas=50):
        """Generar evaluaciones de bienestar"""
        
    def crear_graficos(self):
        """Crear todas las visualizaciones"""
```

#### Extensión del Generador

**Agregar nuevo tipo de gráfico:**

```python
def crear_nuevo_grafico(self):
    """Ejemplo de extensión de gráficos"""
    # 1. Cargar datos
    df_encuestas = pd.read_csv('datos/procesados/encuestas.csv')
    
    # 2. Procesar datos
    datos_procesados = self.procesar_datos_especificos(df_encuestas)
    
    # 3. Crear visualización
    plt.figure(figsize=(12, 8))
    # ... código de matplotlib/seaborn
    
    # 4. Guardar gráfico
    plt.savefig('frontend/static/charts/nuevo_grafico.png', 
                dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
```

### Módulo: Procesador de Formularios (`procesador_formularios.py`)

**Propósito**: Procesar datos de formularios web y generar análisis.

#### Clase Principal: `SistemaProcesadorWeb`

```python
class SistemaProcesadorWeb:
    def __init__(self):
        """Inicializar procesador web"""
        
    def procesar_registro_paciente(self, datos_formulario):
        """Procesar registro de nuevo paciente"""
        
    def procesar_encuesta_bienestar(self, datos_formulario):
        """Procesar evaluación de bienestar"""
        
    def generar_graficos_actualizados(self):
        """Regenerar gráficos con datos actuales"""
```

#### Extensión del Procesador

**Agregar nuevo tipo de procesamiento:**

```python
def procesar_nuevo_formulario(self, datos):
    """Ejemplo de procesamiento personalizado"""
    try:
        # 1. Validar datos
        datos_validados = self.validar_datos_entrada(datos)
        
        # 2. Procesar datos
        resultado = self.logica_procesamiento_especifica(datos_validados)
        
        # 3. Guardar resultado
        self.guardar_datos_procesados(resultado)
        
        # 4. Actualizar visualizaciones
        self.actualizar_graficos_relacionados()
        
        return {"status": "success", "data": resultado}
        
    except Exception as e:
        return {"status": "error", "message": str(e)}
```

### Módulo: Frontend (HTML/CSS/JS)

#### Estructura de Páginas

**Template base:**
```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bienestar Mental - CESDE</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="static/css/custom.css">
</head>
<body>
    <!-- Navegación -->
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
        <!-- ... -->
    </nav>
    
    <!-- Contenido principal -->
    <main class="container-fluid py-4">
        <!-- Contenido específico de página -->
    </main>
    
    <!-- Scripts -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
    <script src="static/js/custom.js"></script>
</body>
</html>
```

#### Agregar Nueva Página

1. **Crear archivo HTML**:
```bash
touch frontend/nueva_seccion.html
```

2. **Agregar navegación**:
```html
<li class="nav-item">
    <a class="nav-link" href="nueva_seccion.html">Nueva Sección</a>
</li>
```

3. **Implementar funcionalidad específica**

## 🔍 Estándares de Código

### Python (PEP 8)

```python
# Importaciones
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Configuración global
plt.style.use('default')
sns.set_palette("husl")

class MiClase:
    """Documentación de clase siguiendo estándares"""
    
    def __init__(self):
        """Constructor con documentación"""
        self.variable_privada = None
        
    def metodo_publico(self, parametro):
        """
        Documentación del método
        
        Args:
            parametro (tipo): Descripción del parámetro
            
        Returns:
            tipo: Descripción del retorno
        """
        return self._metodo_privado(parametro)
        
    def _metodo_privado(self, parametro):
        """Método privado con underscore"""
        # Lógica del método
        pass
```

### HTML/CSS

```html
<!-- Estructura semántica -->
<section class="bienestar-section">
    <header class="section-header">
        <h2 class="section-title">Título de Sección</h2>
    </header>
    
    <article class="content-article">
        <!-- Contenido -->
    </article>
</section>
```

```css
/* CSS organizado por componentes */
.bienestar-section {
    padding: 2rem;
    margin-bottom: 1.5rem;
}

.section-header {
    border-bottom: 2px solid var(--primary-color);
    margin-bottom: 1rem;
}

.section-title {
    color: var(--primary-color);
    font-weight: 600;
}
```

## 📈 Guía de Visualizaciones

### Matplotlib/Seaborn Patterns

#### Configuración Base

```python
import matplotlib.pyplot as plt
import seaborn as sns

# Configuración global
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 12
plt.rcParams['axes.grid'] = True
plt.rcParams['grid.alpha'] = 0.3

# Paleta de colores consistente
colores_cesde = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
```

#### Template de Gráfico

```python
def crear_grafico_template(datos, titulo, archivo_salida):
    """Template reutilizable para gráficos"""
    # Configurar figura
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Crear visualización específica
    # ... código específico del gráfico
    
    # Configurar estilo
    ax.set_title(titulo, fontsize=16, fontweight='bold', pad=20)
    ax.set_xlabel('Etiqueta X', fontsize=12)
    ax.set_ylabel('Etiqueta Y', fontsize=12)
    
    # Mejorar presentación
    plt.tight_layout()
    plt.grid(True, alpha=0.3)
    
    # Guardar
    plt.savefig(f'frontend/static/charts/{archivo_salida}', 
                dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    return f'static/charts/{archivo_salida}'
```

## 🧪 Testing y Validación

### Scripts de Prueba

#### Validación de Datos

```python
def validar_integridad_datos():
    """Validar que los datos estén en formato correcto"""
    errores = []
    
    # Verificar estructura de archivos
    if not os.path.exists('datos/pacientes/'):
        errores.append("Directorio de pacientes no existe")
    
    # Verificar formato de datos
    try:
        df_pacientes = pd.read_csv('datos/procesados/pacientes.csv')
        columnas_requeridas = ['id', 'nombre', 'edad', 'email']
        
        for col in columnas_requeridas:
            if col not in df_pacientes.columns:
                errores.append(f"Columna '{col}' faltante en pacientes")
                
    except Exception as e:
        errores.append(f"Error al leer datos: {e}")
    
    return errores
```

#### Pruebas de Funcionalidad

```python
def probar_generacion_graficos():
    """Probar que se generen todos los gráficos"""
    generador = GeneradorDatosVisualizaciones()
    
    # Ejecutar generación
    generador.crear_graficos()
    
    # Verificar archivos generados
    graficos_esperados = [
        'distribucion_edades.png',
        'radar_bienestar.png',
        'correlacion_niveles.png',
        'tendencias_temporales.png',
        'comparacion_genero.png'
    ]
    
    for grafico in graficos_esperados:
        ruta = f'frontend/static/charts/{grafico}'
        assert os.path.exists(ruta), f"Gráfico {grafico} no generado"
```

### Ejecutar Pruebas

```bash
# Crear script de pruebas
python -c "
import sys
sys.path.append('.')
from pruebas import *

print('🧪 Ejecutando pruebas...')
errores_datos = validar_integridad_datos()
if errores_datos:
    print('❌ Errores en datos:', errores_datos)
else:
    print('✅ Datos válidos')

try:
    probar_generacion_graficos()
    print('✅ Gráficos generados correctamente')
except Exception as e:
    print('❌ Error en gráficos:', e)
"
```

## 🚀 Despliegue

### Servidor de Desarrollo

```bash
# Método 1: Servidor Python simple
python -m http.server 8000 --directory frontend

# Método 2: Con procesamiento en vivo
python demo_web_completo.py
```

### Servidor de Producción (Opcional)

Para entornos de producción, considera:

- **nginx** + **gunicorn** para Python
- **Docker** para containerización
- **SSL/HTTPS** para seguridad

## 📝 Contribución

### Flujo de Desarrollo

1. **Fork del proyecto**
2. **Crear rama de feature**: `git checkout -b feature/nueva-caracteristica`
3. **Desarrollar y probar**
4. **Commit con mensaje descriptivo**
5. **Push y crear Pull Request**

### Estándares de Commit

```bash
# Formato de mensaje
tipo(alcance): descripción breve

cuerpo del mensaje explicando los cambios

# Ejemplos
feat(visualizaciones): agregar gráfico de tendencias semanales
fix(procesador): corregir validación de datos de encuesta
docs(readme): actualizar guía de instalación
```

## 🔧 Herramientas de Desarrollo

### Recomendadas

- **Editor**: Visual Studio Code
- **Linting**: pylint, flake8
- **Formatting**: autopep8, black
- **Testing**: pytest (para pruebas avanzadas)
- **Version Control**: Git

### Scripts Útiles

#### Desarrollo Rápido

```bash
# Script de desarrollo rápido (dev.py)
#!/usr/bin/env python3

import subprocess
import sys

def ejecutar_comando(comando, descripcion):
    print(f"🔧 {descripcion}...")
    try:
        subprocess.run(comando, check=True, shell=True)
        print(f"✅ {descripcion} completado")
    except subprocess.CalledProcessError:
        print(f"❌ Error en {descripcion}")
        sys.exit(1)

def main():
    print("🚀 Iniciando entorno de desarrollo")
    
    # Generar datos
    ejecutar_comando("python generar_datos_graficos.py", "Generando datos")
    
    # Procesar formularios
    ejecutar_comando("python procesador_formularios.py", "Procesando datos")
    
    # Iniciar servidor
    ejecutar_comando("python -m http.server 8000 --directory frontend", "Iniciando servidor")

if __name__ == "__main__":
    main()
```

## 📞 Soporte para Desarrolladores

### Recursos

- **Documentación completa**: `docs/`
- **Ejemplos de código**: `docs/ejemplos/`
- **API Reference**: `docs/api/`

### Contacto

**👨‍💻 Equipo de Desarrollo**: desarrollo@cesde.edu.co

---

*Esta guía está en constante actualización. Contribuye a mejorarla reportando issues o enviando pull requests.*