# 📊 API Reference - Plataforma de Bienestar Mental

## 🎯 Documentación Técnica de APIs

Esta documentación describe las funciones, clases y métodos principales del sistema de bienestar mental, diseñado para desarrolladores que necesiten integrar o extender la funcionalidad.

## 📚 Índice de APIs

- [Generador de Datos](#generador-de-datos)
- [Procesador de Formularios](#procesador-de-formularios)
- [Utilidades de Datos](#utilidades-de-datos)
- [Visualizaciones](#visualizaciones)
- [Validación](#validación)

---

## 🔧 Generador de Datos

### Clase: `GeneradorDatosVisualizaciones`

**Archivo**: `generar_datos_graficos.py`

Clase principal para generar datos de ejemplo y crear visualizaciones para la plataforma.

#### Constructor

```python
def __init__(self)
```

**Descripción**: Inicializa el generador con configuración por defecto.

**Parámetros**: Ninguno

**Ejemplo**:
```python
generador = GeneradorDatosVisualizaciones()
```

#### Métodos Principales

##### `generar_datos_pacientes(num_pacientes=20)`

```python
def generar_datos_pacientes(self, num_pacientes=20):
    """
    Genera datos ficticios de pacientes para pruebas
    
    Args:
        num_pacientes (int): Número de pacientes a generar (default: 20)
        
    Returns:
        List[Dict]: Lista de diccionarios con datos de pacientes
        
    Raises:
        ValueError: Si num_pacientes <= 0
    """
```

**Estructura de datos generados**:
```json
{
    "id": "PAC001",
    "nombre": "Juan Pérez",
    "edad": 25,
    "genero": "Masculino",
    "email": "juan.perez@email.com",
    "telefono": "+57 300 123 4567",
    "fecha_registro": "2024-01-15",
    "carrera": "Ingeniería de Sistemas",
    "semestre": 5
}
```

**Ejemplo de uso**:
```python
generador = GeneradorDatosVisualizaciones()
pacientes = generador.generar_datos_pacientes(10)
print(f"Generados {len(pacientes)} pacientes")
```

##### `generar_datos_encuestas(num_encuestas=50)`

```python
def generar_datos_encuestas(self, num_encuestas=50):
    """
    Genera evaluaciones de bienestar mental ficticias
    
    Args:
        num_encuestas (int): Número de encuestas a generar (default: 50)
        
    Returns:
        List[Dict]: Lista de diccionarios con evaluaciones
        
    Raises:
        ValueError: Si num_encuestas <= 0
    """
```

**Estructura de datos generados**:
```json
{
    "id": "ENC001",
    "paciente_id": "PAC001",
    "fecha": "2024-01-15",
    "nivel_estres": 7,
    "nivel_ansiedad": 5,
    "calidad_sueno": 8,
    "nivel_concentracion": 6,
    "satisfaccion_vida": 7,
    "apoyo_social": 8,
    "actividad_fisica": 5,
    "puntuacion_total": 46
}
```

##### `crear_graficos()`

```python
def crear_graficos(self):
    """
    Genera todas las visualizaciones del sistema
    
    Returns:
        Dict: Información sobre gráficos generados
        
    Raises:
        IOError: Si no se pueden crear los directorios o archivos
    """
```

**Gráficos generados**:
- `distribucion_edades.png`: Histograma de distribución de edades
- `radar_bienestar.png`: Gráfico radar de niveles de bienestar
- `correlacion_niveles.png`: Mapa de calor de correlaciones
- `tendencias_temporales.png`: Líneas de tendencia temporal
- `comparacion_genero.png`: Comparación por género

##### `ejecutar_completo()`

```python
def ejecutar_completo(self):
    """
    Ejecuta el proceso completo de generación
    
    Returns:
        Dict: Resumen de la ejecución completa
    """
```

**Retorna**:
```json
{
    "pacientes_generados": 20,
    "encuestas_generadas": 56,
    "graficos_creados": 5,
    "archivos_csv": 2,
    "tiempo_ejecucion": "00:02:15"
}
```

---

## 🔄 Procesador de Formularios

### Clase: `SistemaProcesadorWeb`

**Archivo**: `procesador_formularios.py`

Procesa datos de formularios web y genera análisis dinámicos.

#### Constructor

```python
def __init__(self)
```

**Descripción**: Inicializa el procesador con rutas y configuración por defecto.

#### Métodos Principales

##### `procesar_registro_paciente(datos_formulario)`

```python
def procesar_registro_paciente(self, datos_formulario):
    """
    Procesa el registro de un nuevo paciente
    
    Args:
        datos_formulario (Dict): Datos del formulario de registro
        
    Returns:
        Dict: Resultado del procesamiento
        
    Raises:
        ValidationError: Si los datos no son válidos
    """
```

**Parámetros esperados**:
```json
{
    "nombre": "string (requerido)",
    "edad": "int (requerido, 16-100)",
    "genero": "string (requerido)",
    "email": "string (requerido, formato email)",
    "telefono": "string (opcional)",
    "carrera": "string (requerido)",
    "semestre": "int (1-10)"
}
```

**Respuesta exitosa**:
```json
{
    "status": "success",
    "message": "Paciente registrado exitosamente",
    "paciente_id": "PAC025",
    "archivo_generado": "datos/pacientes/paciente_PAC025.json"
}
```

##### `procesar_encuesta_bienestar(datos_formulario)`

```python
def procesar_encuesta_bienestar(self, datos_formulario):
    """
    Procesa una evaluación de bienestar mental
    
    Args:
        datos_formulario (Dict): Datos de la evaluación
        
    Returns:
        Dict: Resultado del procesamiento con análisis
        
    Raises:
        ValidationError: Si los datos no son válidos
    """
```

**Parámetros esperados**:
```json
{
    "paciente_id": "string (requerido)",
    "nivel_estres": "int (1-10)",
    "nivel_ansiedad": "int (1-10)",
    "calidad_sueno": "int (1-10)",
    "nivel_concentracion": "int (1-10)",
    "satisfaccion_vida": "int (1-10)",
    "apoyo_social": "int (1-10)",
    "actividad_fisica": "int (1-10)"
}
```

##### `generar_graficos_actualizados()`

```python
def generar_graficos_actualizados(self):
    """
    Regenera gráficos con datos actuales
    
    Returns:
        List[str]: Lista de archivos de gráficos generados
    """
```

##### `obtener_estadisticas_generales()`

```python
def obtener_estadisticas_generales(self):
    """
    Calcula estadísticas generales del sistema
    
    Returns:
        Dict: Estadísticas calculadas
    """
```

**Respuesta**:
```json
{
    "total_pacientes": 25,
    "total_encuestas": 68,
    "promedio_bienestar": 6.8,
    "paciente_mas_reciente": "2024-01-20",
    "distribucion_genero": {
        "Masculino": 12,
        "Femenino": 13
    },
    "promedio_edad": 22.4
}
```

---

## 🔍 Utilidades de Datos

### Funciones de Validación

#### `validar_datos_paciente(datos)`

```python
def validar_datos_paciente(datos):
    """
    Valida datos de paciente antes de procesamiento
    
    Args:
        datos (Dict): Datos del paciente a validar
        
    Returns:
        Tuple[bool, List[str]]: (esValido, listaErrores)
    """
```

**Validaciones aplicadas**:
- Campos requeridos presentes
- Formato de email válido
- Edad en rango válido (16-100)
- Semestre en rango válido (1-10)
- Longitud de nombre (2-100 caracteres)

#### `validar_datos_encuesta(datos)`

```python
def validar_datos_encuesta(datos):
    """
    Valida datos de encuesta de bienestar
    
    Args:
        datos (Dict): Datos de la encuesta a validar
        
    Returns:
        Tuple[bool, List[str]]: (esValido, listaErrores)
    """
```

### Funciones de Conversión

#### `convertir_json_a_csv(tipo_datos)`

```python
def convertir_json_a_csv(tipo_datos):
    """
    Convierte archivos JSON individuales a CSV consolidado
    
    Args:
        tipo_datos (str): 'pacientes' o 'encuestas'
        
    Returns:
        str: Ruta del archivo CSV generado
        
    Raises:
        FileNotFoundError: Si no existen archivos JSON
    """
```

#### `calcular_puntuacion_bienestar(datos_encuesta)`

```python
def calcular_puntuacion_bienestar(datos_encuesta):
    """
    Calcula puntuación total de bienestar
    
    Args:
        datos_encuesta (Dict): Datos de evaluación
        
    Returns:
        int: Puntuación total (7-70)
    """
```

**Fórmula**:
```
puntuacion_total = nivel_estres + nivel_ansiedad + calidad_sueno + 
                   nivel_concentracion + satisfaccion_vida + 
                   apoyo_social + actividad_fisica
```

---

## 📊 Visualizaciones

### Funciones de Gráficos

#### `crear_grafico_distribucion_edades(df_pacientes)`

```python
def crear_grafico_distribucion_edades(df_pacientes):
    """
    Crea histograma de distribución de edades
    
    Args:
        df_pacientes (pandas.DataFrame): DataFrame con datos de pacientes
        
    Returns:
        str: Ruta del archivo de imagen generado
    """
```

**Configuración del gráfico**:
- Tamaño: 12x8 inches
- DPI: 300
- Bins: 10
- Color: Azul (#1f77b4)
- Grid: Activado con alpha 0.3

#### `crear_grafico_radar_bienestar(df_encuestas)`

```python
def crear_grafico_radar_bienestar(df_encuestas):
    """
    Crea gráfico radar de niveles promedio de bienestar
    
    Args:
        df_encuestas (pandas.DataFrame): DataFrame con evaluaciones
        
    Returns:
        str: Ruta del archivo de imagen generado
    """
```

#### `crear_mapa_calor_correlaciones(df_encuestas)`

```python
def crear_mapa_calor_correlaciones(df_encuestas):
    """
    Crea mapa de calor de correlaciones entre variables
    
    Args:
        df_encuestas (pandas.DataFrame): DataFrame con evaluaciones
        
    Returns:
        str: Ruta del archivo de imagen generado
    """
```

**Configuración**:
- Método de correlación: Pearson
- Formato de anotaciones: .2f
- Mapa de colores: 'coolwarm'
- Rango: -1 a 1

#### `crear_tendencias_temporales(df_encuestas)`

```python
def crear_tendencias_temporales(df_encuestas):
    """
    Crea gráfico de líneas de tendencias temporales
    
    Args:
        df_encuestas (pandas.DataFrame): DataFrame con evaluaciones
        
    Returns:
        str: Ruta del archivo de imagen generado
    """
```

---

## ✅ Validación y Errores

### Excepciones Personalizadas

#### `ValidationError`

```python
class ValidationError(Exception):
    """Excepción para errores de validación de datos"""
    
    def __init__(self, campo, valor, mensaje):
        self.campo = campo
        self.valor = valor
        self.mensaje = mensaje
        super().__init__(f"Error en {campo}: {mensaje}")
```

#### `DataProcessingError`

```python
class DataProcessingError(Exception):
    """Excepción para errores en procesamiento de datos"""
    pass
```

### Códigos de Estado

| Código | Descripción | Uso |
|--------|-------------|-----|
| `success` | Operación exitosa | Procesamiento correcto |
| `validation_error` | Error de validación | Datos inválidos |
| `file_error` | Error de archivo | Problemas de I/O |
| `processing_error` | Error de procesamiento | Error en lógica |

### Manejo de Errores

#### Estructura de Respuesta de Error

```json
{
    "status": "error",
    "error_type": "validation_error",
    "message": "Descripción del error",
    "details": {
        "campo": "email",
        "valor": "email_invalido",
        "razon": "Formato de email inválido"
    },
    "timestamp": "2024-01-20T10:30:00Z"
}
```

---

## 🔧 Configuración

### Variables de Configuración

#### Rutas del Sistema

```python
CONFIG = {
    "DATOS_DIR": "datos",
    "PACIENTES_DIR": "datos/pacientes",
    "ENCUESTAS_DIR": "datos/encuestas", 
    "PROCESADOS_DIR": "datos/procesados",
    "GRAFICOS_DIR": "frontend/static/charts",
    "FRONTEND_DIR": "frontend"
}
```

#### Parámetros de Visualización

```python
GRAF_CONFIG = {
    "FIGURE_SIZE": (12, 8),
    "DPI": 300,
    "FONT_SIZE": 12,
    "TITLE_SIZE": 16,
    "COLORS": ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd'],
    "BACKGROUND_COLOR": 'white'
}
```

---

## 📋 Ejemplos de Uso

### Ejemplo Completo: Procesamiento de Registro

```python
from procesador_formularios import SistemaProcesadorWeb

# Inicializar procesador
procesador = SistemaProcesadorWeb()

# Datos de ejemplo
datos_paciente = {
    "nombre": "Ana García",
    "edad": 20,
    "genero": "Femenino", 
    "email": "ana.garcia@cesde.edu.co",
    "telefono": "+57 301 234 5678",
    "carrera": "Psicología",
    "semestre": 4
}

# Procesar registro
try:
    resultado = procesador.procesar_registro_paciente(datos_paciente)
    
    if resultado["status"] == "success":
        print(f"✅ Paciente registrado: {resultado['paciente_id']}")
    else:
        print(f"❌ Error: {resultado['message']}")
        
except Exception as e:
    print(f"💥 Error inesperado: {e}")
```

### Ejemplo: Generación de Visualizaciones

```python
from generar_datos_graficos import GeneradorDatosVisualizaciones

# Crear generador
generador = GeneradorDatosVisualizaciones()

# Generar datos de prueba
pacientes = generador.generar_datos_pacientes(15)
encuestas = generador.generar_datos_encuestas(40)

# Crear gráficos
resultado = generador.crear_graficos()

print(f"📊 Gráficos creados: {len(resultado['graficos'])}")
print(f"📁 Ubicación: {resultado['directorio']}")
```

---

## 🔗 Enlaces Relacionados

- [Guía de Usuario](guias/guia_usuario.md)
- [Guía de Instalación](guias/instalacion.md) 
- [Guía de Desarrollo](guias/desarrollo.md)
- [Ejemplos Prácticos](ejemplos/)

---

**📧 Soporte Técnico**: desarrollo@cesde.edu.co

**📚 Documentación actualizada**: Enero 2024