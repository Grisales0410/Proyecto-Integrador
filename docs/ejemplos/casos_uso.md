# 💡 Ejemplos Prácticos - Plataforma de Bienestar Mental

## 🎯 Casos de Uso Reales

Esta documentación presenta ejemplos prácticos de uso de la plataforma de bienestar mental, desde casos básicos hasta implementaciones avanzadas.

## 📚 Índice de Ejemplos

- [Uso Básico del Sistema](#uso-básico-del-sistema)
- [Procesamiento de Datos](#procesamiento-de-datos)
- [Visualizaciones Personalizadas](#visualizaciones-personalizadas)
- [Integración con Datos Externos](#integración-con-datos-externos)
- [Casos de Uso Académicos](#casos-de-uso-académicos)

---

## 🚀 Uso Básico del Sistema

### Ejemplo 1: Primer Uso de la Plataforma

**Escenario**: Un administrador del CESDE quiere configurar y usar la plataforma por primera vez.

#### Paso 1: Instalación y Configuración

```bash
# 1. Navegar al directorio del proyecto
cd "C:\Users\[usuario]\plataforma-bienestar-mental"

# 2. Verificar instalación de Python
python --version

# 3. Instalar dependencias
pip install pandas matplotlib seaborn numpy

# 4. Generar datos de ejemplo
python generar_datos_graficos.py
```

**Salida esperada**:
```
🚀 Iniciando generación completa de datos y visualizaciones
============================================================
📊 Generando datos de ejemplo...
✅ Generados 20 pacientes y 56 encuestas

📈 Generando visualizaciones...
✅ Gráfico de distribución de edades creado
✅ Gráfico radar de bienestar creado  
✅ Mapa de calor de correlaciones creado
✅ Gráfico de tendencias temporales creado
✅ Comparación por género creada

📋 Resumen de generación:
   👥 20 pacientes registrados
   📝 56 encuestas procesadas
   📊 5 gráficos generados
   💾 2 archivos CSV creados

✅ Generación completa terminada
```

#### Paso 2: Iniciar el Servidor Web

```bash
# Iniciar servidor
python -m http.server 8000 --directory frontend
```

#### Paso 3: Acceder a la Plataforma

1. Abrir navegador web
2. Ir a: `http://localhost:8000/index.html`
3. Navegar por las diferentes secciones

### Ejemplo 2: Registro de Nuevo Estudiante

**Escenario**: Un estudiante del CESDE quiere registrarse en la plataforma.

#### Datos del Estudiante

```json
{
    "nombre": "Carlos Martínez",
    "edad": 22,
    "genero": "Masculino",
    "email": "carlos.martinez@cesde.edu.co", 
    "telefono": "+57 312 345 6789",
    "carrera": "Desarrollo de Software",
    "semestre": 6
}
```

#### Proceso de Registro

1. **Ir a la página de registro**: `http://localhost:8000/registro.html`
2. **Completar el formulario** con los datos del estudiante
3. **Enviar formulario**
4. **Verificar confirmación de registro**

#### Validación del Registro

```python
# Script para verificar el registro
import json
import os

def verificar_registro(email_estudiante):
    """Verificar que el estudiante fue registrado correctamente"""
    
    # Buscar en archivos de pacientes
    directorio_pacientes = "datos/pacientes"
    
    for archivo in os.listdir(directorio_pacientes):
        if archivo.endswith('.json'):
            with open(f"{directorio_pacientes}/{archivo}", 'r', encoding='utf-8') as f:
                datos = json.load(f)
                
                if datos.get('email') == email_estudiante:
                    print(f"✅ Estudiante encontrado:")
                    print(f"   ID: {datos['id']}")
                    print(f"   Nombre: {datos['nombre']}")
                    print(f"   Carrera: {datos['carrera']}")
                    print(f"   Archivo: {archivo}")
                    return datos
    
    print(f"❌ Estudiante con email {email_estudiante} no encontrado")
    return None

# Ejecutar verificación
resultado = verificar_registro("carlos.martinez@cesde.edu.co")
```

---

## 📊 Procesamiento de Datos

### Ejemplo 3: Análisis de Encuesta de Bienestar

**Escenario**: Procesar una evaluación de bienestar mental de un estudiante.

#### Datos de la Encuesta

```python
datos_encuesta = {
    "paciente_id": "PAC015",
    "nivel_estres": 8,
    "nivel_ansiedad": 6,
    "calidad_sueno": 4,
    "nivel_concentracion": 5,
    "satisfaccion_vida": 6,
    "apoyo_social": 7,
    "actividad_fisica": 3
}
```

#### Procesamiento Completo

```python
from procesador_formularios import SistemaProcesadorWeb
import pandas as pd

# Inicializar procesador
procesador = SistemaProcesadorWeb()

# Procesar encuesta
try:
    resultado = procesador.procesar_encuesta_bienestar(datos_encuesta)
    
    print("📋 Resultado del procesamiento:")
    print(f"   Status: {resultado['status']}")
    print(f"   ID Encuesta: {resultado['encuesta_id']}")
    print(f"   Puntuación Total: {resultado['puntuacion_total']}")
    print(f"   Nivel de Riesgo: {resultado['nivel_riesgo']}")
    
    # Mostrar interpretación
    interpretacion = resultado['interpretacion']
    print(f"\n🔍 Interpretación:")
    print(f"   {interpretacion['descripcion']}")
    print(f"   Recomendaciones: {interpretacion['recomendaciones']}")
    
except Exception as e:
    print(f"❌ Error al procesar encuesta: {e}")
```

#### Análisis Avanzado

```python
def analizar_tendencias_estudiante(paciente_id):
    """Analizar tendencias de un estudiante específico"""
    
    # Cargar datos históricos
    df_encuestas = pd.read_csv('datos/procesados/encuestas.csv')
    
    # Filtrar por estudiante
    encuestas_estudiante = df_encuestas[df_encuestas['paciente_id'] == paciente_id]
    
    if encuestas_estudiante.empty:
        print(f"❌ No se encontraron encuestas para {paciente_id}")
        return
    
    # Calcular estadísticas
    stats = {
        'total_encuestas': len(encuestas_estudiante),
        'promedio_estres': encuestas_estudiante['nivel_estres'].mean(),
        'promedio_ansiedad': encuestas_estudiante['nivel_ansiedad'].mean(),
        'promedio_bienestar': encuestas_estudiante['puntuacion_total'].mean(),
        'ultima_evaluacion': encuestas_estudiante['fecha'].max(),
        'tendencia_estres': 'mejorando' if encuestas_estudiante['nivel_estres'].iloc[-1] < encuestas_estudiante['nivel_estres'].iloc[0] else 'empeorando'
    }
    
    print(f"📊 Análisis de tendencias para {paciente_id}:")
    print(f"   Total evaluaciones: {stats['total_encuestas']}")
    print(f"   Promedio estrés: {stats['promedio_estres']:.1f}/10")
    print(f"   Promedio ansiedad: {stats['promedio_ansiedad']:.1f}/10")
    print(f"   Promedio bienestar: {stats['promedio_bienestar']:.1f}/70")
    print(f"   Última evaluación: {stats['ultima_evaluacion']}")
    print(f"   Tendencia estrés: {stats['tendencia_estres']}")
    
    return stats

# Ejecutar análisis
analisis = analizar_tendencias_estudiante("PAC015")
```

---

## 📈 Visualizaciones Personalizadas

### Ejemplo 4: Gráfico Personalizado por Carrera

**Escenario**: Crear visualizaciones específicas para analizar el bienestar por programa académico.

#### Código de Implementación

```python
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def crear_analisis_por_carrera():
    """Crear análisis de bienestar por carrera"""
    
    # Cargar datos
    df_pacientes = pd.read_csv('datos/procesados/pacientes.csv')
    df_encuestas = pd.read_csv('datos/procesados/encuestas.csv')
    
    # Combinar datos
    df_completo = pd.merge(df_encuestas, df_pacientes, 
                          left_on='paciente_id', right_on='id')
    
    # Calcular promedios por carrera
    analisis_carrera = df_completo.groupby('carrera').agg({
        'nivel_estres': 'mean',
        'nivel_ansiedad': 'mean',
        'calidad_sueno': 'mean',
        'puntuacion_total': 'mean',
        'paciente_id': 'count'
    }).round(2)
    
    analisis_carrera.columns = ['Estrés', 'Ansiedad', 'Calidad Sueño', 
                               'Bienestar Total', 'Num. Estudiantes']
    
    # Crear visualización
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    
    # Gráfico 1: Niveles promedio por carrera
    analisis_carrera[['Estrés', 'Ansiedad', 'Calidad Sueño']].plot(
        kind='bar', ax=ax1, color=['#ff7f7f', '#ffb347', '#87ceeb'])
    ax1.set_title('Niveles Promedio de Bienestar por Carrera', fontsize=14, fontweight='bold')
    ax1.set_ylabel('Nivel (1-10)')
    ax1.legend()
    ax1.tick_params(axis='x', rotation=45)
    
    # Gráfico 2: Bienestar total por carrera
    analisis_carrera['Bienestar Total'].plot(
        kind='bar', ax=ax2, color='#98fb98')
    ax2.set_title('Puntuación Total de Bienestar por Carrera', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Puntuación Total (7-70)')
    ax2.tick_params(axis='x', rotation=45)
    
    # Gráfico 3: Número de estudiantes por carrera
    analisis_carrera['Num. Estudiantes'].plot(
        kind='pie', ax=ax3, autopct='%1.1f%%', startangle=90)
    ax3.set_title('Distribución de Estudiantes por Carrera', fontsize=14, fontweight='bold')
    
    # Gráfico 4: Correlación entre variables
    correlacion = df_completo[['nivel_estres', 'nivel_ansiedad', 'calidad_sueno', 'puntuacion_total']].corr()
    sns.heatmap(correlacion, annot=True, cmap='coolwarm', center=0, ax=ax4)
    ax4.set_title('Correlación entre Variables de Bienestar', fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('frontend/static/charts/analisis_por_carrera.png', 
                dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Mostrar estadísticas
    print("📊 Análisis por Carrera:")
    print(analisis_carrera)
    
    return 'static/charts/analisis_por_carrera.png'

# Ejecutar análisis
ruta_grafico = crear_analisis_por_carrera()
print(f"✅ Gráfico guardado en: {ruta_grafico}")
```

### Ejemplo 5: Dashboard Interactivo en HTML

**Escenario**: Crear una página HTML que muestre el análisis por carreras.

#### Archivo HTML

```html
<!-- Archivo: frontend/analisis_carreras.html -->
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Análisis por Carreras - Bienestar Mental CESDE</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-primary">
        <div class="container">
            <a class="navbar-brand" href="index.html">
                <i class="fas fa-heart"></i> Bienestar Mental CESDE
            </a>
        </div>
    </nav>

    <main class="container-fluid py-4">
        <div class="row">
            <div class="col-12">
                <h1 class="text-center mb-4">📊 Análisis por Carreras Académicas</h1>
            </div>
        </div>

        <div class="row">
            <!-- Gráfico principal -->
            <div class="col-12 mb-4">
                <div class="card">
                    <div class="card-header bg-info text-white">
                        <h5 class="mb-0">🎓 Comparación entre Programas Académicos</h5>
                    </div>
                    <div class="card-body text-center">
                        <img src="static/charts/analisis_por_carrera.png" 
                             class="img-fluid" 
                             alt="Análisis por Carrera"
                             style="max-width: 100%; height: auto;">
                    </div>
                </div>
            </div>
        </div>

        <div class="row">
            <!-- Interpretación -->
            <div class="col-md-6 mb-4">
                <div class="card h-100">
                    <div class="card-header bg-success text-white">
                        <h5 class="mb-0">🔍 Interpretación de Resultados</h5>
                    </div>
                    <div class="card-body">
                        <ul class="list-group list-group-flush">
                            <li class="list-group-item">
                                <strong>Desarrollo de Software:</strong> 
                                Niveles moderados de estrés, buena calidad de sueño
                            </li>
                            <li class="list-group-item">
                                <strong>Psicología:</strong> 
                                Mayor consciencia del bienestar mental
                            </li>
                            <li class="list-group-item">
                                <strong>Administración:</strong> 
                                Balance equilibrado en todas las variables
                            </li>
                        </ul>
                    </div>
                </div>
            </div>

            <!-- Recomendaciones -->
            <div class="col-md-6 mb-4">
                <div class="card h-100">
                    <div class="card-header bg-warning text-dark">
                        <h5 class="mb-0">💡 Recomendaciones por Programa</h5>
                    </div>
                    <div class="card-body">
                        <div class="accordion" id="recomendacionesAccordion">
                            <div class="accordion-item">
                                <h2 class="accordion-header">
                                    <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" data-bs-target="#recom1">
                                        Desarrollo de Software
                                    </button>
                                </h2>
                                <div id="recom1" class="accordion-collapse collapse" data-bs-parent="#recomendacionesAccordion">
                                    <div class="accordion-body">
                                        <ul>
                                            <li>Talleres de manejo del tiempo</li>
                                            <li>Pausas activas durante programación</li>
                                            <li>Técnicas de relajación muscular</li>
                                        </ul>
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </main>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

---

## 🔄 Integración con Datos Externos

### Ejemplo 6: Importar Datos desde Excel

**Escenario**: Un psicólogo tiene datos de estudiantes en una hoja de Excel y quiere importarlos a la plataforma.

#### Estructura del Excel

| Nombre | Edad | Género | Email | Carrera | Estrés | Ansiedad |
|--------|------|--------|-------|---------|--------|----------|
| Juan P | 20 | M | juan@cesde.edu.co | Software | 7 | 5 |
| María G | 22 | F | maria@cesde.edu.co | Psicología | 4 | 3 |

#### Script de Importación

```python
import pandas as pd
import json
import os
from datetime import datetime

def importar_desde_excel(archivo_excel):
    """Importar datos desde archivo Excel"""
    
    try:
        # Leer archivo Excel
        df = pd.read_excel(archivo_excel)
        
        print(f"📄 Leyendo archivo: {archivo_excel}")
        print(f"📊 Filas encontradas: {len(df)}")
        
        # Validar columnas requeridas
        columnas_requeridas = ['Nombre', 'Edad', 'Género', 'Email', 'Carrera']
        columnas_faltantes = [col for col in columnas_requeridas if col not in df.columns]
        
        if columnas_faltantes:
            print(f"❌ Columnas faltantes: {columnas_faltantes}")
            return False
        
        # Procesar cada fila
        pacientes_importados = 0
        encuestas_importadas = 0
        
        for index, fila in df.iterrows():
            # Crear paciente
            paciente_id = f"IMP{str(index + 1).zfill(3)}"
            
            datos_paciente = {
                "id": paciente_id,
                "nombre": fila['Nombre'],
                "edad": int(fila['Edad']),
                "genero": "Masculino" if fila['Género'].upper() == 'M' else "Femenino",
                "email": fila['Email'],
                "telefono": fila.get('Teléfono', ''),
                "carrera": fila['Carrera'],
                "semestre": int(fila.get('Semestre', 1)),
                "fecha_registro": datetime.now().strftime("%Y-%m-%d")
            }
            
            # Guardar paciente
            with open(f'datos/pacientes/paciente_{paciente_id}.json', 'w', encoding='utf-8') as f:
                json.dump(datos_paciente, f, ensure_ascii=False, indent=2)
            
            pacientes_importados += 1
            
            # Crear encuesta si hay datos de bienestar
            if 'Estrés' in fila and pd.notna(fila['Estrés']):
                encuesta_id = f"ENC_IMP{str(index + 1).zfill(3)}"
                
                datos_encuesta = {
                    "id": encuesta_id,
                    "paciente_id": paciente_id,
                    "fecha": datetime.now().strftime("%Y-%m-%d"),
                    "nivel_estres": int(fila.get('Estrés', 5)),
                    "nivel_ansiedad": int(fila.get('Ansiedad', 5)),
                    "calidad_sueno": int(fila.get('Sueño', 7)),
                    "nivel_concentracion": int(fila.get('Concentración', 6)),
                    "satisfaccion_vida": int(fila.get('Satisfacción', 7)),
                    "apoyo_social": int(fila.get('Apoyo', 8)),
                    "actividad_fisica": int(fila.get('Actividad', 5))
                }
                
                # Calcular puntuación total
                puntuacion = sum([
                    datos_encuesta["nivel_estres"],
                    datos_encuesta["nivel_ansiedad"], 
                    datos_encuesta["calidad_sueno"],
                    datos_encuesta["nivel_concentracion"],
                    datos_encuesta["satisfaccion_vida"],
                    datos_encuesta["apoyo_social"],
                    datos_encuesta["actividad_fisica"]
                ])
                
                datos_encuesta["puntuacion_total"] = puntuacion
                
                # Guardar encuesta
                with open(f'datos/encuestas/encuesta_{encuesta_id}.json', 'w', encoding='utf-8') as f:
                    json.dump(datos_encuesta, f, ensure_ascii=False, indent=2)
                
                encuestas_importadas += 1
        
        print(f"✅ Importación completada:")
        print(f"   👥 Pacientes importados: {pacientes_importados}")
        print(f"   📝 Encuestas importadas: {encuestas_importadas}")
        
        # Regenerar archivos CSV
        from procesador_formularios import SistemaProcesadorWeb
        procesador = SistemaProcesadorWeb()
        procesador.generar_csv_consolidados()
        
        print(f"📊 Archivos CSV actualizados")
        
        return True
        
    except Exception as e:
        print(f"❌ Error durante importación: {e}")
        return False

# Ejemplo de uso
if __name__ == "__main__":
    archivo = "datos_estudiantes.xlsx"
    exito = importar_desde_excel(archivo)
    
    if exito:
        print("🎉 ¡Importación exitosa!")
    else:
        print("💥 La importación falló")
```

---

## 🎓 Casos de Uso Académicos

### Ejemplo 7: Reporte Semestral para Coordinadores

**Escenario**: Un coordinador académico necesita un reporte consolidado del bienestar de estudiantes para presentar en comité académico.

#### Script de Generación de Reporte

```python
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt

def generar_reporte_semestral():
    """Generar reporte completo del semestre"""
    
    # Cargar datos
    df_pacientes = pd.read_csv('datos/procesados/pacientes.csv')
    df_encuestas = pd.read_csv('datos/procesados/encuestas.csv')
    
    # Combinar datos
    df_completo = pd.merge(df_encuestas, df_pacientes, 
                          left_on='paciente_id', right_on='id')
    
    # Calcular métricas
    fecha_actual = datetime.now()
    fecha_inicio_semestre = fecha_actual - timedelta(days=120)  # 4 meses
    
    reporte = {
        'periodo': f"{fecha_inicio_semestre.strftime('%Y-%m-%d')} a {fecha_actual.strftime('%Y-%m-%d')}",
        'total_estudiantes': len(df_pacientes),
        'total_evaluaciones': len(df_encuestas),
        'promedio_edad': df_pacientes['edad'].mean(),
        'distribucion_genero': df_pacientes['genero'].value_counts().to_dict(),
        'programas_academicos': df_pacientes['carrera'].value_counts().to_dict(),
        'metricas_bienestar': {
            'estres_promedio': df_encuestas['nivel_estres'].mean(),
            'ansiedad_promedio': df_encuestas['nivel_ansiedad'].mean(),
            'sueno_promedio': df_encuestas['calidad_sueno'].mean(),
            'bienestar_general': df_encuestas['puntuacion_total'].mean()
        },
        'estudiantes_riesgo': len(df_encuestas[df_encuestas['puntuacion_total'] < 35]),
        'estudiantes_optimo': len(df_encuestas[df_encuestas['puntuacion_total'] > 55])
    }
    
    # Generar gráfico resumen
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    
    # Distribución por género
    generos = list(reporte['distribucion_genero'].keys())
    valores_genero = list(reporte['distribucion_genero'].values())
    ax1.pie(valores_genero, labels=generos, autopct='%1.1f%%', startangle=90)
    ax1.set_title('Distribución por Género')
    
    # Programas académicos
    programas = list(reporte['programas_academicos'].keys())
    valores_programas = list(reporte['programas_academicos'].values())
    ax2.bar(range(len(programas)), valores_programas, color=['#ff9999', '#66b3ff', '#99ff99', '#ffcc99'])
    ax2.set_title('Estudiantes por Programa')
    ax2.set_xticks(range(len(programas)))
    ax2.set_xticklabels(programas, rotation=45, ha='right')
    
    # Niveles de bienestar
    metricas = ['Estrés', 'Ansiedad', 'Sueño', 'Bienestar\nGeneral']
    valores_bienestar = [
        reporte['metricas_bienestar']['estres_promedio'],
        reporte['metricas_bienestar']['ansiedad_promedio'],
        reporte['metricas_bienestar']['sueno_promedio'],
        reporte['metricas_bienestar']['bienestar_general'] / 7  # Normalizar a escala 1-10
    ]
    colors = ['#ff6b6b', '#ffa726', '#66bb6a', '#42a5f5']
    bars = ax3.bar(metricas, valores_bienestar, color=colors)
    ax3.set_title('Promedios de Bienestar')
    ax3.set_ylabel('Nivel (1-10)')
    ax3.set_ylim(0, 10)
    
    # Agregar valores en las barras
    for bar, valor in zip(bars, valores_bienestar):
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height + 0.1,
                f'{valor:.1f}', ha='center', va='bottom')
    
    # Clasificación de estudiantes
    categorias = ['Riesgo', 'Normal', 'Óptimo']
    total_estudiantes = len(df_encuestas)
    normales = total_estudiantes - reporte['estudiantes_riesgo'] - reporte['estudiantes_optimo']
    valores_clasificacion = [reporte['estudiantes_riesgo'], normales, reporte['estudiantes_optimo']]
    
    ax4.bar(categorias, valores_clasificacion, color=['#f44336', '#ff9800', '#4caf50'])
    ax4.set_title('Clasificación de Bienestar')
    ax4.set_ylabel('Número de Estudiantes')
    
    # Agregar valores en las barras
    for i, valor in enumerate(valores_clasificacion):
        ax4.text(i, valor + 0.5, str(valor), ha='center', va='bottom')
    
    plt.suptitle(f'Reporte Semestral de Bienestar Mental - CESDE\n{reporte["periodo"]}', 
                fontsize=16, fontweight='bold', y=0.98)
    plt.tight_layout()
    plt.subplots_adjust(top=0.93)
    
    # Guardar gráfico
    plt.savefig('frontend/static/charts/reporte_semestral.png', 
                dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    # Generar reporte en texto
    reporte_texto = f"""
📊 REPORTE SEMESTRAL DE BIENESTAR MENTAL - CESDE
{'=' * 60}

📅 Período: {reporte['periodo']}

👥 DATOS DEMOGRÁFICOS:
   • Total estudiantes evaluados: {reporte['total_estudiantes']}
   • Total evaluaciones realizadas: {reporte['total_evaluaciones']}
   • Edad promedio: {reporte['promedio_edad']:.1f} años
   
   • Distribución por género:
     - Femenino: {reporte['distribucion_genero'].get('Femenino', 0)} ({reporte['distribucion_genero'].get('Femenino', 0)/reporte['total_estudiantes']*100:.1f}%)
     - Masculino: {reporte['distribucion_genero'].get('Masculino', 0)} ({reporte['distribucion_genero'].get('Masculino', 0)/reporte['total_estudiantes']*100:.1f}%)

📚 PROGRAMAS ACADÉMICOS:
"""
    
    for programa, cantidad in reporte['programas_academicos'].items():
        porcentaje = cantidad / reporte['total_estudiantes'] * 100
        reporte_texto += f"   • {programa}: {cantidad} estudiantes ({porcentaje:.1f}%)\n"
    
    reporte_texto += f"""
📈 MÉTRICAS DE BIENESTAR (Escala 1-10):
   • Nivel de estrés promedio: {reporte['metricas_bienestar']['estres_promedio']:.1f}
   • Nivel de ansiedad promedio: {reporte['metricas_bienestar']['ansiedad_promedio']:.1f}
   • Calidad de sueño promedio: {reporte['metricas_bienestar']['sueno_promedio']:.1f}
   • Bienestar general: {reporte['metricas_bienestar']['bienestar_general']:.1f}/70

🚨 CLASIFICACIÓN DE RIESGO:
   • Estudiantes en riesgo: {reporte['estudiantes_riesgo']} ({reporte['estudiantes_riesgo']/total_estudiantes*100:.1f}%)
   • Estudiantes normales: {normales} ({normales/total_estudiantes*100:.1f}%)
   • Estudiantes con bienestar óptimo: {reporte['estudiantes_optimo']} ({reporte['estudiantes_optimo']/total_estudiantes*100:.1f}%)

💡 RECOMENDACIONES:
   • Implementar talleres de manejo del estrés
   • Promover actividades de relajación
   • Seguimiento especial a estudiantes en riesgo
   • Fortalecer redes de apoyo estudiantil

📧 Reporte generado el: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
    
    # Guardar reporte en archivo
    with open('docs/reportes/reporte_semestral.txt', 'w', encoding='utf-8') as f:
        f.write(reporte_texto)
    
    print("📄 Reporte semestral generado:")
    print(f"   📊 Gráfico: frontend/static/charts/reporte_semestral.png")
    print(f"   📝 Texto: docs/reportes/reporte_semestral.txt")
    
    return reporte

# Ejecutar generación de reporte
if __name__ == "__main__":
    reporte = generar_reporte_semestral()
    print("\n" + "="*60)
    print("🎉 ¡Reporte semestral generado exitosamente!")
```

---

## 🔧 Automatización y Scripts Útiles

### Ejemplo 8: Script de Mantenimiento Automático

**Escenario**: Automatizar tareas de mantenimiento diarias del sistema.

#### Script de Mantenimiento

```python
#!/usr/bin/env python3
"""
Script de mantenimiento automático
Ejecutar diariamente para mantener el sistema actualizado
"""

import os
import json
import shutil
from datetime import datetime, timedelta
import pandas as pd

def limpiar_archivos_temporales():
    """Limpiar archivos temporales antiguos"""
    print("🧹 Limpiando archivos temporales...")
    
    temp_dirs = ['temp', 'cache', 'logs']
    archivos_eliminados = 0
    
    for temp_dir in temp_dirs:
        if os.path.exists(temp_dir):
            for archivo in os.listdir(temp_dir):
                ruta_archivo = os.path.join(temp_dir, archivo)
                if os.path.isfile(ruta_archivo):
                    # Eliminar archivos más antiguos de 7 días
                    tiempo_creacion = os.path.getctime(ruta_archivo)
                    if datetime.now() - datetime.fromtimestamp(tiempo_creacion) > timedelta(days=7):
                        os.remove(ruta_archivo)
                        archivos_eliminados += 1
    
    print(f"   ✅ {archivos_eliminados} archivos temporales eliminados")

def validar_integridad_datos():
    """Validar que todos los datos estén íntegros"""
    print("🔍 Validando integridad de datos...")
    
    errores = []
    
    # Verificar estructura de directorios
    directorios_requeridos = [
        'datos', 'datos/pacientes', 'datos/encuestas', 
        'datos/procesados', 'frontend/static/charts'
    ]
    
    for directorio in directorios_requeridos:
        if not os.path.exists(directorio):
            errores.append(f"Directorio faltante: {directorio}")
    
    # Verificar archivos JSON
    if os.path.exists('datos/pacientes'):
        for archivo in os.listdir('datos/pacientes'):
            if archivo.endswith('.json'):
                try:
                    with open(f'datos/pacientes/{archivo}', 'r', encoding='utf-8') as f:
                        json.load(f)
                except json.JSONDecodeError:
                    errores.append(f"JSON inválido: {archivo}")
    
    if errores:
        print(f"   ❌ {len(errores)} errores encontrados:")
        for error in errores:
            print(f"      • {error}")
    else:
        print("   ✅ Todos los datos están íntegros")
    
    return len(errores) == 0

def crear_backup():
    """Crear respaldo de datos"""
    print("💾 Creando respaldo de datos...")
    
    fecha = datetime.now().strftime("%Y%m%d_%H%M%S")
    directorio_backup = f"backups/backup_{fecha}"
    
    try:
        # Crear directorio de backup
        os.makedirs(directorio_backup, exist_ok=True)
        
        # Copiar datos
        if os.path.exists('datos'):
            shutil.copytree('datos', f'{directorio_backup}/datos')
        
        # Copiar configuración importante
        archivos_importantes = [
            'README_NUEVO.md',
            'generar_datos_graficos.py',
            'procesador_formularios.py'
        ]
        
        for archivo in archivos_importantes:
            if os.path.exists(archivo):
                shutil.copy2(archivo, directorio_backup)
        
        print(f"   ✅ Backup creado en: {directorio_backup}")
        return True
        
    except Exception as e:
        print(f"   ❌ Error al crear backup: {e}")
        return False

def actualizar_estadisticas():
    """Actualizar estadísticas del sistema"""
    print("📊 Actualizando estadísticas...")
    
    try:
        # Cargar datos
        df_pacientes = pd.read_csv('datos/procesados/pacientes.csv')
        df_encuestas = pd.read_csv('datos/procesados/encuestas.csv')
        
        estadisticas = {
            'fecha_actualizacion': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'total_pacientes': len(df_pacientes),
            'total_encuestas': len(df_encuestas),
            'promedio_edad': float(df_pacientes['edad'].mean()),
            'distribucion_genero': df_pacientes['genero'].value_counts().to_dict(),
            'programas_mas_comunes': df_pacientes['carrera'].value_counts().head(3).to_dict(),
            'promedio_bienestar': float(df_encuestas['puntuacion_total'].mean()),
            'estudiantes_riesgo': int(len(df_encuestas[df_encuestas['puntuacion_total'] < 35]))
        }
        
        # Guardar estadísticas
        with open('datos/procesados/estadisticas_sistema.json', 'w', encoding='utf-8') as f:
            json.dump(estadisticas, f, ensure_ascii=False, indent=2)
        
        print(f"   ✅ Estadísticas actualizadas")
        print(f"      📊 {estadisticas['total_pacientes']} pacientes")
        print(f"      📝 {estadisticas['total_encuestas']} encuestas")
        print(f"      🚨 {estadisticas['estudiantes_riesgo']} en riesgo")
        
        return True
        
    except Exception as e:
        print(f"   ❌ Error al actualizar estadísticas: {e}")
        return False

def main():
    """Ejecutar rutina de mantenimiento completa"""
    print("🚀 Iniciando mantenimiento automático del sistema")
    print("=" * 60)
    
    tareas_exitosas = 0
    total_tareas = 4
    
    # Ejecutar tareas
    if crear_backup():
        tareas_exitosas += 1
    
    limpiar_archivos_temporales()
    tareas_exitosas += 1
    
    if validar_integridad_datos():
        tareas_exitosas += 1
    
    if actualizar_estadisticas():
        tareas_exitosas += 1
    
    # Resumen
    print("\n" + "=" * 60)
    print(f"📋 Resumen del mantenimiento:")
    print(f"   ✅ Tareas completadas: {tareas_exitosas}/{total_tareas}")
    print(f"   🕒 Hora de finalización: {datetime.now().strftime('%H:%M:%S')}")
    
    if tareas_exitosas == total_tareas:
        print("🎉 ¡Mantenimiento completado exitosamente!")
    else:
        print("⚠️ Algunas tareas fallaron. Revisar logs.")
    
    return tareas_exitosas == total_tareas

if __name__ == "__main__":
    main()
```

---

## 📧 Automatización de Reportes por Email

### Ejemplo 9: Envío Automático de Alertas

**Escenario**: Enviar alertas automáticas cuando se detecten estudiantes en riesgo.

```python
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import pandas as pd

def detectar_estudiantes_riesgo():
    """Detectar estudiantes que requieren atención"""
    
    df_encuestas = pd.read_csv('datos/procesados/encuestas.csv')
    df_pacientes = pd.read_csv('datos/procesados/pacientes.csv')
    
    # Combinar datos
    df_completo = pd.merge(df_encuestas, df_pacientes, 
                          left_on='paciente_id', right_on='id')
    
    # Identificar estudiantes en riesgo
    estudiantes_riesgo = df_completo[
        (df_completo['puntuacion_total'] < 35) |
        (df_completo['nivel_estres'] >= 8) |
        (df_completo['nivel_ansiedad'] >= 8)
    ]
    
    return estudiantes_riesgo

def generar_alerta_email(estudiantes_riesgo):
    """Generar contenido del email de alerta"""
    
    if len(estudiantes_riesgo) == 0:
        return None
    
    contenido = f"""
📢 ALERTA DE BIENESTAR ESTUDIANTIL - CESDE

Se han detectado {len(estudiantes_riesgo)} estudiantes que requieren atención inmediata:

"""
    
    for _, estudiante in estudiantes_riesgo.iterrows():
        contenido += f"""
👤 {estudiante['nombre']}
   📧 {estudiante['email']}
   🎓 {estudiante['carrera']} - Semestre {estudiante['semestre']}
   📊 Puntuación: {estudiante['puntuacion_total']}/70
   🚨 Estrés: {estudiante['nivel_estres']}/10
   😰 Ansiedad: {estudiante['nivel_ansiedad']}/10
   
"""
    
    contenido += """
💡 Acciones recomendadas:
• Contactar inmediatamente a los estudiantes
• Programar cita con psicólogo del CESDE
• Activar protocolo de seguimiento especial
• Informar a coordinadores académicos

📞 Contacto de emergencia: 
   Bienestar Estudiantil: (+57) 4 444-4444
   Psicología: psicologo@cesde.edu.co

---
Este mensaje fue generado automáticamente por el Sistema de Bienestar Mental CESDE.
"""
    
    return contenido

# Ejemplo de configuración para envío
def enviar_alerta(destinatarios, contenido):
    """Enviar email de alerta (configuración de ejemplo)"""
    
    # NOTA: Configurar con credenciales reales del CESDE
    smtp_server = "smtp.cesde.edu.co"
    smtp_port = 587
    usuario = "sistema.bienestar@cesde.edu.co"
    password = "PASSWORD_SEGURO"
    
    try:
        # Configurar mensaje
        mensaje = MIMEMultipart()
        mensaje['From'] = usuario
        mensaje['To'] = ", ".join(destinatarios)
        mensaje['Subject'] = "🚨 ALERTA: Estudiantes en riesgo detectados"
        
        mensaje.attach(MIMEText(contenido, 'plain', 'utf-8'))
        
        # Enviar email
        servidor = smtplib.SMTP(smtp_server, smtp_port)
        servidor.starttls()
        servidor.login(usuario, password)
        servidor.send_message(mensaje)
        servidor.quit()
        
        print("✅ Alerta enviada exitosamente")
        return True
        
    except Exception as e:
        print(f"❌ Error al enviar alerta: {e}")
        return False

# Ejecutar sistema de alertas
if __name__ == "__main__":
    estudiantes = detectar_estudiantes_riesgo()
    
    if len(estudiantes) > 0:
        contenido = generar_alerta_email(estudiantes)
        destinatarios = [
            "coordinador.bienestar@cesde.edu.co",
            "psicologo@cesde.edu.co",
            "rectoria@cesde.edu.co"
        ]
        
        print(f"🚨 {len(estudiantes)} estudiantes en riesgo detectados")
        print("📧 Enviando alerta...")
        
        # enviar_alerta(destinatarios, contenido)  # Descomentar para envío real
    else:
        print("✅ No hay estudiantes en riesgo en este momento")
```

---

## 🎯 Conclusión

Estos ejemplos demuestran la versatilidad y potencia de la plataforma de bienestar mental del CESDE. Desde casos básicos de uso hasta implementaciones avanzadas con automatización y alertas.

### 📚 Recursos Adicionales

- [Documentación API](../api/referencia_api.md)
- [Guía de Desarrollo](../guias/desarrollo.md)
- [Guía de Usuario](../guias/guia_usuario.md)

### 🆘 Soporte

Para más ejemplos o dudas específicas:
- **📧 Email**: soporte.bienestar@cesde.edu.co
- **📞 Teléfono**: (+57) 4 444-4444

---

*Documentación actualizada: Enero 2024*