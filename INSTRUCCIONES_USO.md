# 🚀 INSTRUCCIONES DE USO - PLATAFORMA BIENESTAR MENTAL CESDE

## 📋 GUÍA RÁPIDA DE EJECUCIÓN

### ⚡ INICIO RÁPIDO - NUEVA VERSIÓN AUTOMATIZADA

#### Opción 1: Ejecutor Automático (RECOMENDADO) ✅
```bash
# Navegar al directorio del proyecto
cd "C:\Users\[TU_USUARIO]\OneDrive - Seguros Suramericana, S.A\Escritorio\Proyecto cesde\plataforma-bienestar-mental"

# Ejecutar script automatizado (hace todo automáticamente)
python ejecutar_plataforma.py
```

#### Opción 2: Script Windows ✅
```bash
# Doble clic en el archivo o desde terminal:
EJECUTAR.bat
```

#### Opción 3: Ejecución Manual (Tradicional)
```bash
# 1. Navegar al directorio del proyecto
cd "C:\Users\[TU_USUARIO]\OneDrive - Seguros Suramericana, S.A\Escritorio\Proyecto cesde\plataforma-bienestar-mental"

# 2. Generar datos de ejemplo
python generar_datos_graficos.py

# 3. Iniciar servidor web
cd frontend
python -m http.server 9000
```

### 🌐 ACCESO A LA PLATAFORMA

**URL Principal**: http://localhost:9000

### 📚 DOCUMENTACIÓN ACTUALIZADA

- **📋 README.md** - Guía principal unificada con navegación por audiencias
- **📊 ANALISIS_CUMPLIMIENTO_PROYECTO_INTEGRADOR.md** - Evaluación académica completa
- **📁 docs/** - Documentación técnica especializada

---

## 📊 FUNCIONES PRINCIPALES

### 1. 👤 REGISTRO DE ESTUDIANTES
- **URL**: http://localhost:9000/registro.html
- **Función**: Registrar nuevos estudiantes del CESDE
- **Datos**: Nombre, edad, género, email, carrera, semestre

### 2. 📝 EVALUACIÓN DE BIENESTAR
- **URL**: http://localhost:9000/encuesta.html
- **Función**: Evaluación psicológica de 11 dimensiones
- **Escala**: 1-10 puntos por dimensión
- **Cálculo**: Puntuación automática y nivel de riesgo

### 3. 📊 DASHBOARD DE CONTROL
- **URL**: http://localhost:9000/dashboard.html
- **Función**: Panel de control con estadísticas
- **Datos**: Métricas en tiempo real, indicadores visuales

### 4. 📈 ANÁLISIS VISUAL
- **URL**: http://localhost:9000/analisis.html
- **Función**: Gráficos científicos y tendencias
- **Visualizaciones**: 5 tipos de gráficos especializados

---

## 🔧 COMANDOS TÉCNICOS

### Generar Datos de Ejemplo
```bash
python generar_datos_graficos.py
```
**Resultado**: 20 pacientes + 60+ encuestas + 5 gráficos

### Procesar Formularios Web
```bash
python procesador_formularios.py
```
**Función**: Procesar datos de formularios web

### Iniciar Servidor Web
```bash
cd frontend
python -m http.server 9000
```
**Servidor**: Puerto 9000 (http://localhost:9000)

---

## 📁 ESTRUCTURA DE ARCHIVOS

```
plataforma-bienestar-mental/
├── 📂 datos/                      # Datos del sistema
│   ├── pacientes/                 # JSON individuales
│   ├── encuestas/                 # Evaluaciones
│   └── procesados/                # CSV consolidados
├── 📂 frontend/                   # Aplicación web
│   ├── static/charts/             # Gráficos generados
│   ├── index.html                 # Página principal
│   ├── registro.html              # Formulario registro
│   ├── encuesta.html              # Evaluación bienestar
│   ├── dashboard.html             # Panel control
│   └── analisis.html              # Gráficos científicos
├── 📂 docs/                       # Documentación completa
├── 🐍 generar_datos_graficos.py   # Generador principal
├── 🐍 procesador_formularios.py   # Procesador web
├── 📋 README.md                   # Documentación principal
└── 📋 INSTRUCCIONES_USO.md        # Este archivo
```

---

## 🎯 FLUJO DE TRABAJO TÍPICO

### Para Coordinadores Académicos:

1. **Ejecutar sistema**: Seguir "INICIO RÁPIDO"
2. **Acceder dashboard**: http://localhost:9000/dashboard.html
3. **Ver análisis**: http://localhost:9000/analisis.html
4. **Revisar datos**: Carpeta `datos/procesados/`

### Para Estudiantes:

1. **Registrarse**: http://localhost:9000/registro.html
2. **Completar evaluación**: http://localhost:9000/encuesta.html
3. **Ver resultados**: El sistema calcula automáticamente

### Para Desarrolladores:

1. **Modificar código**: Archivos `.py` en raíz
2. **Personalizar frontend**: Archivos en `frontend/`
3. **Consultar documentación**: Carpeta `docs/`

---

## ⚙️ CONFIGURACIÓN DE DEPENDENCIAS

### Librerías Requeridas:
```bash
pip install pandas matplotlib seaborn numpy
```

### Verificar Instalación:
```python
import pandas, matplotlib, seaborn, numpy
print("✅ Todas las librerías disponibles")
```

---

## 🌐 URLS COMPLETAS DE ACCESO

| Página | URL Directa | Función |
|--------|-------------|---------|
| **Principal** | http://localhost:9000 | Página de inicio |
| **Registro** | http://localhost:9000/registro.html | Registrar estudiantes |
| **Encuesta** | http://localhost:9000/encuesta.html | Evaluación bienestar |
| **Dashboard** | http://localhost:9000/dashboard.html | Panel de control |
| **Análisis** | http://localhost:9000/analisis.html | Gráficos científicos |

---

## 🚨 SOLUCIÓN DE PROBLEMAS

### Error 404 - Archivo no encontrado
**Causa**: No estás en el directorio correcto
**Solución**:
```bash
cd "plataforma-bienestar-mental\frontend"
python -m http.server 9000
```

### Error - Puerto ocupado
**Causa**: Puerto 9000 en uso
**Solución**: Usar puerto diferente
```bash
python -m http.server 8080
```
Acceder a: http://localhost:8080

### Error - Python no encontrado
**Causa**: Python no instalado o no en PATH
**Solución**: 
1. Instalar Python desde python.org
2. Agregar al PATH del sistema

### No se generan gráficos
**Causa**: Librerías faltantes
**Solución**:
```bash
pip install pandas matplotlib seaborn numpy
```

---

## 🎓 USO ACADÉMICO - CESDE

### Objetivo Educativo:
- Demostrar implementación de sistema web con Python
- Aplicar análisis de datos con pandas
- Crear visualizaciones científicas
- Integrar frontend y backend

### Competencias Desarrolladas:
- Programación Python avanzada
- Manipulación de datos
- Desarrollo web
- Análisis estadístico
- Documentación técnica

### Evaluación del Proyecto:
- ✅ Funcionalidad completa
- ✅ Interfaz web profesional
- ✅ Análisis de datos robusto
- ✅ Documentación exhaustiva
- ✅ Código limpio y organizado

---

## 📞 SOPORTE TÉCNICO

**Proyecto**: Plataforma de Bienestar Mental
**Institución**: CESDE
**Año**: 2025
**Tecnologías**: Python, HTML5, Bootstrap, pandas, matplotlib

**Para soporte adicional**: Consultar documentación en carpeta `docs/`

---

*¡Sistema completamente funcional y listo para demostración académica!* 🎉