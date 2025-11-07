# 📖 Guía de Usuario - Plataforma de Bienestar Mental

## 🎯 Introducción

Esta guía te ayudará a utilizar todas las funcionalidades de la Plataforma de Bienestar Mental del CESDE de manera efectiva.

## 🚀 Primeros Pasos

### 1. Acceso al Sistema

1. **Abrir navegador web** (Chrome, Firefox, Edge, Safari)
2. **Navegar a**: http://localhost:8000/index.html
3. **Explorar las páginas disponibles** usando el menú de navegación

### 2. Páginas Principales

| Página | URL | Descripción |
|--------|-----|-------------|
| 🏠 Inicio | `/index.html` | Información general del sistema |
| 👤 Registro | `/registro.html` | Formulario para nuevos pacientes |
| 📝 Encuesta | `/encuesta.html` | Evaluación de bienestar mental |
| 📊 Dashboard | `/dashboard.html` | Panel de métricas interactivo |
| 📈 Análisis | `/analisis.html` | Visualizaciones completas |

## 👤 Registro de Pacientes

### Completar el Formulario

1. **Información Personal**
   - Nombres completos
   - Apellidos completos
   - Edad (18-25 años típicamente)
   - Género

2. **Información Académica**
   - Programa académico
   - Semestre actual

3. **Información de Contacto**
   - Teléfono
   - Email institucional

### Validaciones

- ✅ Todos los campos son **obligatorios**
- ✅ El email debe tener **formato válido**
- ✅ La edad debe estar en **rango apropiado**
- ✅ Se genera automáticamente un **ID único** (PAC001, PAC002, etc.)

### Después del Registro

- Los datos se guardan **automáticamente**
- Se crea un archivo JSON individual
- Se actualiza la base de datos CSV
- Se puede proceder con la **evaluación de bienestar**

## 📝 Evaluación de Bienestar

### Dimensiones Evaluadas

La encuesta evalúa **11 dimensiones** del bienestar mental:

1. **🔴 Nivel de Estrés**: ¿Qué tan estresado te sientes actualmente?
2. **🟡 Ansiedad**: ¿Qué tan ansioso te sientes en general?
3. **🔵 Estado Depresivo**: ¿Has experimentado sentimientos de tristeza prolongada?
4. **🟢 Calidad del Sueño**: ¿Cómo calificarías tu calidad de sueño?
5. **🟠 Actividad Física**: ¿Qué tan activo físicamente eres?
6. **🟣 Apoyo Social**: ¿Qué tan fuerte sientes que es tu red de apoyo?
7. **🔷 Satisfacción Vital**: ¿Qué tan satisfecho estás con tu vida actual?
8. **🟤 Manejo de Emociones**: ¿Qué tan bien manejas tus emociones?
9. **⚫ Estrés Laboral/Académico**: ¿Qué tan estresado te sientes por estudios/trabajo?
10. **🔶 Relaciones Familiares**: ¿Cómo describirías tus relaciones familiares?
11. **⚪ Autopercepción de Salud**: ¿Cómo percibes tu salud general?

### Escala de Respuestas

Cada pregunta usa una **escala de 1 a 10**:

- **1-3**: 🔴 Nivel bajo/problemático
- **4-6**: 🟡 Nivel medio/moderado  
- **7-8**: 🟢 Nivel bueno/positivo
- **9-10**: 💚 Nivel excelente/óptimo

### Proceso de Evaluación

1. **Leer cada pregunta** cuidadosamente
2. **Seleccionar el número** que mejor represente tu estado
3. **Ser honesto** en las respuestas para obtener resultados precisos
4. **Completar todas las preguntas** (obligatorio)
5. **Enviar el formulario** para procesar resultados

### Cálculo de Puntuación

El sistema calcula automáticamente:

- **Puntuación Total**: 0-100 puntos
- **Nivel de Riesgo**: Alto, Medio, o Bajo
- **Perfil Individual**: Gráfico radar personalizado

## 📊 Dashboard - Panel de Control

### Métricas Principales

El dashboard muestra cuatro métricas clave:

1. **Puntuación General** (0-100)
   - Anillo de progreso circular
   - Código de colores por nivel
   - Tendencia comparativa

2. **Nivel de Riesgo**
   - Alto (rojo): 0-49 puntos
   - Medio (amarillo): 50-69 puntos  
   - Bajo (verde): 70-100 puntos

3. **Estado Emocional**
   - Categorización cualitativa
   - Basado en algoritmo de análisis
   - Indicadores de tendencia

4. **Recomendaciones**
   - Número de sugerencias disponibles
   - Personalizadas según perfil
   - Recursos de apoyo específicos

### Información del Paciente

- **ID del Paciente**: Identificador único
- **Última Evaluación**: Fecha del último test
- **Evaluaciones Totales**: Contador histórico
- **Tendencia**: Indicador de progreso

### Análisis Detallado

#### Puntuaciones por Dimensión

Barras de progreso que muestran:
- Valor numérico (1-10)
- Porcentaje relativo
- Código de colores por nivel
- Comparación con promedios

#### Alertas del Sistema

- 🟢 **Fortalezas identificadas**
- 🟡 **Áreas de atención**  
- 🔴 **Necesidad de seguimiento**

### Plan de Seguimiento

- **Próxima Evaluación**: Fecha recomendada
- **Objetivo Principal**: Meta específica
- **Meta de Puntuación**: Puntaje objetivo

## 📈 Análisis Visual Completo

### Tipos de Gráficos

#### 1. Gráfico Radar Individual
- **Propósito**: Perfil multidimensional del paciente
- **Interpretación**: 
  - Áreas amplias = fortalezas
  - Áreas estrechas = oportunidades de mejora
  - Forma general = patrón de bienestar

#### 2. Barras por Dimensión
- **Propósito**: Comparación poblacional
- **Interpretación**:
  - Verde (8-10): Dimensión saludable
  - Amarillo (6-7.9): Atención moderada
  - Rojo (1-5.9): Requiere intervención

#### 3. Heatmap de Correlaciones
- **Propósito**: Relaciones entre variables
- **Interpretación**:
  - Azul intenso: Correlación positiva fuerte
  - Rojo intenso: Correlación negativa fuerte
  - Blanco: Sin correlación significativa

#### 4. Tendencias Temporales
- **Propósito**: Evolución en el tiempo
- **Interpretación**:
  - Línea ascendente: Mejora del bienestar
  - Línea descendente: Deterioro del bienestar
  - Línea estable: Mantenimiento del estado

#### 5. Distribución de Riesgo
- **Propósito**: Análisis poblacional de riesgo
- **Interpretación**:
  - Gráfico circular: Porcentajes por nivel
  - Histograma: Distribución de puntuaciones

### Funcionalidades Interactivas

- **📱 Vista Ampliada**: Click en cualquier gráfico
- **🔄 Regenerar**: Actualizar con nuevos datos
- **💾 Exportar**: Descargar gráficos en alta resolución
- **📊 Filtros**: Seleccionar períodos específicos

## 🎯 Casos de Uso Específicos

### Para Estudiantes

1. **Autoevaluación Regular**
   - Completar encuesta mensualmente
   - Revisar tendencias personales
   - Identificar patrones de estrés

2. **Seguimiento de Progreso**
   - Comparar evaluaciones anteriores
   - Establecer metas de bienestar
   - Monitorear mejoras

### Para Psicólogos

1. **Evaluación Rápida**
   - Usar resultados como screening inicial
   - Identificar áreas prioritarias
   - Complementar evaluación clínica

2. **Seguimiento de Tratamiento**
   - Monitorear progreso de intervenciones
   - Ajustar estrategias terapéuticas
   - Documentar mejoras objetivas

### Para Administradores

1. **Análisis Institucional**
   - Identificar tendencias poblacionales
   - Evaluar efectividad de programas
   - Planificar recursos de apoyo

2. **Reportes Ejecutivos**
   - Generar estadísticas para dirección
   - Justificar inversiones en bienestar
   - Comparar períodos académicos

## ⚠️ Consideraciones Importantes

### Privacidad y Confidencialidad

- Los datos son **estrictamente confidenciales**
- Solo personal autorizado puede acceder
- Se siguen protocolos de protección de datos
- No se comparte información sin consentimiento

### Limitaciones del Sistema

- **No es un diagnóstico clínico**
- **No reemplaza evaluación profesional**
- Es una herramienta de **screening y seguimiento**
- Los resultados deben interpretarse en contexto

### Recomendaciones de Uso

- Completar evaluaciones en **ambiente tranquilo**
- Ser **honesto** en las respuestas
- **No influenciar** las respuestas de otros
- Buscar **ayuda profesional** si es necesario

## 🆘 Soporte y Ayuda

### Problemas Técnicos

Si experimentas problemas técnicos:

1. **Refrescar la página** (F5 o Ctrl+R)
2. **Verificar conexión** a internet
3. **Cambiar de navegador** si persiste
4. **Contactar soporte técnico** del CESDE

### Interpretación de Resultados

Para dudas sobre interpretación:

1. **Consultar esta guía** en detalle
2. **Revisar ejemplos** en la documentación
3. **Contactar al equipo** de psicología del CESDE
4. **Solicitar cita** para interpretación profesional

### Recursos Adicionales

- 📖 [Guía de Instalación](instalacion.md)
- 🎨 [Guía de Desarrollo](desarrollo.md)
- 📊 [Documentación API](../api/)
- 💡 [Ejemplos de Uso](../ejemplos/)

---

**📞 Contacto de Soporte**: soporte.bienestar@cesde.edu.co

**🕐 Horario de Atención**: Lunes a Viernes, 8:00 AM - 6:00 PM