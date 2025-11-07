#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sistema de Procesamiento de Formularios Web
Maneja formularios de registro y encuestas, genera gráficos dinámicamente
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import json
import os

# Base path para datos dentro de la carpeta del proyecto
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATOS_DIR = os.path.join(BASE_DIR, 'datos')
PROCESADOS_DIR = os.path.join(DATOS_DIR, 'procesados')
PACIENTES_CSV = os.path.join(PROCESADOS_DIR, 'pacientes.csv')
ENCUESTAS_CSV = os.path.join(PROCESADOS_DIR, 'encuestas.csv')
PACIENTES_JSON_DIR = os.path.join(DATOS_DIR, 'pacientes')
ENCUESTAS_JSON_DIR = os.path.join(DATOS_DIR, 'encuestas')
from pathlib import Path
import sys

class SistemaProcesadorWeb:
    def generar_todos_los_graficos_radar(self):
        """Genera el gráfico radar fijo para todos los pacientes con encuestas"""
        if self.df_encuestas.empty:
            print("⚠️ No hay encuestas para generar gráficos radar.")
            return
        pacientes_con_encuesta = self.df_encuestas['id_paciente'].unique()
        for pid in pacientes_con_encuesta:
            self.generar_grafico_radar(pid)
        print(f"✅ Gráficos radar generados para {len(pacientes_con_encuesta)} pacientes.")
    """Sistema principal para procesar formularios web y generar visualizaciones"""
    
    def __init__(self):
        self.setup_sistema()
        
    def setup_sistema(self):
        """Configurar el sistema"""
        # Configurar matplotlib
        plt.style.use('default')
        plt.rcParams['figure.figsize'] = (12, 8)
        plt.rcParams['figure.dpi'] = 100
        plt.rcParams['savefig.bbox'] = 'tight'
        plt.rcParams['savefig.facecolor'] = 'white'
        
        # Crear directorios
        self.directorios = [
            'datos/pacientes',
            'datos/encuestas',
            'datos/procesados',
            'frontend/static/charts',
            'frontend/static/reports'
        ]
        
        for directorio in self.directorios:
            Path(directorio).mkdir(parents=True, exist_ok=True)
        
        # Cargar datos existentes
        self.cargar_datos()
    
    def cargar_datos(self):
        """Cargar datos existentes"""
        try:
            pacientes_path = PACIENTES_CSV
            encuestas_path = ENCUESTAS_CSV
            
            if os.path.exists(pacientes_path):
                self.df_pacientes = pd.read_csv(pacientes_path)
            else:
                self.df_pacientes = pd.DataFrame()
                
            if os.path.exists(encuestas_path):
                self.df_encuestas = pd.read_csv(encuestas_path)
            else:
                self.df_encuestas = pd.DataFrame()
                
            print(f"📊 Datos cargados: {len(self.df_pacientes)} pacientes, {len(self.df_encuestas)} encuestas")
            
        except Exception as e:
            print(f"⚠️ Error cargando datos: {e}")
            self.df_pacientes = pd.DataFrame()
            self.df_encuestas = pd.DataFrame()
    
    def procesar_formulario_registro(self, datos):
        """Procesar formulario de registro de paciente"""
        try:
            # Generar ID único
            num_pacientes = len(self.df_pacientes) + 1
            paciente_id = f"PAC{num_pacientes:03d}"
            
            # Crear registro
            nuevo_paciente = {
                'id_paciente': paciente_id,
                'nombres': datos.get('nombres', ''),
                'apellidos': datos.get('apellidos', ''),
                'edad': int(datos.get('edad', 0)),
                'genero': datos.get('genero', ''),
                'programa_academico': datos.get('programa', ''),
                'semestre': int(datos.get('semestre', 0)),
                'telefono': datos.get('telefono', ''),
                'email': datos.get('email', ''),
                'fecha_registro': datetime.now().isoformat()
            }
            
            # Agregar a DataFrame
            if self.df_pacientes.empty:
                self.df_pacientes = pd.DataFrame([nuevo_paciente])
            else:
                nuevo_df = pd.DataFrame([nuevo_paciente])
                self.df_pacientes = pd.concat([self.df_pacientes, nuevo_df], ignore_index=True)
            
            # Guardar archivos
            self.guardar_registro_individual(nuevo_paciente, paciente_id)
            self.df_pacientes.to_csv(PACIENTES_CSV, index=False, encoding='utf-8')
            
            print(f"✅ Paciente registrado: {paciente_id}")
            return paciente_id
            
        except Exception as e:
            print(f"❌ Error en registro: {e}")
            return None
    
    def procesar_formulario_encuesta(self, datos, paciente_id=None):
        """Procesar formulario de encuesta de bienestar"""
        try:
            if not paciente_id:
                if not self.df_pacientes.empty:
                    paciente_id = self.df_pacientes.iloc[-1]['id_paciente']
                else:
                    paciente_id = 'PAC001'
            
            # Crear registro de encuesta usando los nombres reales del formulario
            nueva_encuesta = {
                'id_paciente': paciente_id,
                'fecha_encuesta': datetime.now().isoformat(),
                'estres_nivel': int(datos.get('estres_nivel', 5)),
                'ansiedad_nivel': int(datos.get('ansiedad_nivel', 5)),
                'depresion_nivel': int(datos.get('depresion_nivel', 5)),
                'calidad_sueno': int(datos.get('calidad_sueno', 5)),
                'actividad_fisica': int(datos.get('actividad_fisica', 5)),
                'apoyo_social': int(datos.get('apoyo_social', 5)),
                'satisfaccion_vida': int(datos.get('satisfaccion_vida', 5)),
                'manejo_emociones': int(datos.get('manejo_emociones', 5)),
                'estres_trabajo': int(datos.get('estres_trabajo', 5)),
                'relaciones_familiares': int(datos.get('relaciones_familiares', 5)),
                'autopercepcion_salud': int(datos.get('autopercepcion_salud', 5))
            }
            
            # Calcular métricas
            nueva_encuesta['puntuacion_total'] = self.calcular_puntuacion(nueva_encuesta)
            nueva_encuesta['nivel_riesgo'] = self.determinar_riesgo(nueva_encuesta['puntuacion_total'])
            
            # Agregar a DataFrame
            if self.df_encuestas.empty:
                self.df_encuestas = pd.DataFrame([nueva_encuesta])
            else:
                nuevo_df = pd.DataFrame([nueva_encuesta])
                self.df_encuestas = pd.concat([self.df_encuestas, nuevo_df], ignore_index=True)
            
            # Guardar archivos
            self.guardar_encuesta_individual(nueva_encuesta, paciente_id)
            self.df_encuestas.to_csv(ENCUESTAS_CSV, index=False, encoding='utf-8')
            
            # Generar gráfico actualizado
            grafico_path = self.generar_grafico_radar(paciente_id)
            
            resultado = {
                'paciente_id': paciente_id,
                'puntuacion': nueva_encuesta['puntuacion_total'],
                'nivel_riesgo': nueva_encuesta['nivel_riesgo'],
                'grafico_radar': grafico_path,
                'fecha': nueva_encuesta['fecha_encuesta']
            }
            
            print(f"✅ Encuesta procesada para {paciente_id}")
            print(f"📊 Puntuación: {resultado['puntuacion']}/100 - Riesgo: {resultado['nivel_riesgo']}")
            
            return resultado
            
        except Exception as e:
            print(f"❌ Error en encuesta: {e}")
            return None
    
    def guardar_registro_individual(self, paciente, paciente_id):
        """Guardar registro individual del paciente"""
        os.makedirs(PACIENTES_JSON_DIR, exist_ok=True)
        filename = os.path.join(PACIENTES_JSON_DIR, f'registro_{paciente_id}.json')
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(paciente, f, ensure_ascii=False, indent=2)

    def guardar_encuesta_individual(self, encuesta, paciente_id):
        """Guardar encuesta individual"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        os.makedirs(ENCUESTAS_JSON_DIR, exist_ok=True)
        filename = os.path.join(ENCUESTAS_JSON_DIR, f'encuesta_{paciente_id}_{timestamp}.json')
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(encuesta, f, ensure_ascii=False, indent=2)
    
    def calcular_puntuacion(self, encuesta):
        """Calcular puntuación de bienestar"""
        pesos = {
            'estres_nivel': -1.5,
            'ansiedad_nivel': -1.5,
            'depresion_nivel': -2.0,
            'calidad_sueno': 1.2,
            'actividad_fisica': 1.0,
            'apoyo_social': 1.3,
            'satisfaccion_vida': 1.5,
            'manejo_emociones': 1.0,
            'estres_trabajo': -0.8,
            'relaciones_familiares': 0.8,
            'autopercepcion_salud': 1.0
        }
        
        score = 50  # Punto neutral
        
        for dimension, peso in pesos.items():
            if dimension in encuesta:
                score += encuesta[dimension] * peso
        
        return max(0, min(100, round(score)))
    
    def determinar_riesgo(self, puntuacion):
        """Determinar nivel de riesgo"""
        if puntuacion >= 70:
            return 'Bajo'
        elif puntuacion >= 50:
            return 'Medio'
        else:
            return 'Alto'
    
    def generar_grafico_radar(self, paciente_id):
        """Generar gráfico radar para paciente específico"""
        try:
            if self.df_encuestas.empty:
                return None
            
            # Obtener última encuesta del paciente
            datos_paciente = self.df_encuestas[
                self.df_encuestas['id_paciente'] == paciente_id
            ]
            
            if datos_paciente.empty:
                return None
            
            ultima_encuesta = datos_paciente.iloc[-1]
            
            # Preparar datos para radar
            dimensiones = {
                'Calidad Sueño': ultima_encuesta['calidad_sueno'],
                'Actividad Física': ultima_encuesta['actividad_fisica'],
                'Apoyo Social': ultima_encuesta['apoyo_social'],
                'Satisfacción Vital': ultima_encuesta['satisfaccion_vida'],
                'Manejo Emocional': ultima_encuesta['manejo_emociones'],
                'Relaciones Familiares': ultima_encuesta['relaciones_familiares'],
                'Salud General': ultima_encuesta['autopercepcion_salud'],
                'Control Estrés': 10 - ultima_encuesta['estres_nivel']
            }
            
            # Crear gráfico
            fig, ax = plt.subplots(figsize=(10, 10), subplot_kw={'projection': 'polar'})
            
            # Calcular ángulos
            angulos = np.linspace(0, 2 * np.pi, len(dimensiones), endpoint=False).tolist()
            angulos += angulos[:1]  # Cerrar el polígono
            
            # Valores
            valores = list(dimensiones.values())
            valores += valores[:1]  # Cerrar el polígono
            
            # Dibujar radar
            ax.plot(angulos, valores, 'o-', linewidth=3, color='#2c5282', markersize=8)
            ax.fill(angulos, valores, alpha=0.25, color='#63b3ed')
            
            # Configurar ejes
            ax.set_xticks(angulos[:-1])
            ax.set_xticklabels(dimensiones.keys(), fontsize=11)
            ax.set_ylim(0, 10)
            ax.set_yticks([2, 4, 6, 8, 10])
            ax.grid(True, alpha=0.3)
            
            # Título y métricas
            puntuacion = ultima_encuesta['puntuacion_total']
            nivel_riesgo = ultima_encuesta['nivel_riesgo']
            
            plt.title(f'Perfil de Bienestar Mental - {paciente_id}', 
                     size=16, fontweight='bold', pad=30)
            
            plt.figtext(0.5, 0.02, 
                       f'Puntuación Total: {puntuacion}/100 | Nivel de Riesgo: {nivel_riesgo}',
                       ha='center', fontsize=14, fontweight='bold')
            
            # Guardar
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'radar_{paciente_id}_{timestamp}.png'
            filepath = f'frontend/static/charts/{filename}'
            # Guardar con timestamp
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            # Guardar con nombre fijo para dashboard
            nombre_fijo = f'frontend/static/charts/radar_{paciente_id}_20251031.png'
            plt.savefig(nombre_fijo, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"❌ Error generando radar: {e}")
            return None
    
    def generar_graficos_completos(self):
        """Generar conjunto completo de gráficos"""
        try:
            if self.df_encuestas.empty:
                print("⚠️ No hay datos de encuestas para generar gráficos")
                return []
            
            graficos = []
            
            # 1. Gráfico de barras por dimensiones
            barras_path = self.generar_barras_dimensiones()
            if barras_path:
                graficos.append(('Barras Dimensiones', barras_path))
            
            # 2. Distribución de riesgo
            distribucion_path = self.generar_distribucion_riesgo()
            if distribucion_path:
                graficos.append(('Distribución Riesgo', distribucion_path))
            
            # 3. Heatmap de correlaciones
            if len(self.df_encuestas) > 5:  # Mínimo para correlaciones
                heatmap_path = self.generar_heatmap_correlaciones()
                if heatmap_path:
                    graficos.append(('Heatmap Correlaciones', heatmap_path))
            
            # 4. Tendencias (si hay suficientes datos)
            if len(self.df_encuestas) > 3:
                tendencias_path = self.generar_tendencias()
                if tendencias_path:
                    graficos.append(('Tendencias Temporales', tendencias_path))
            
            print(f"✅ Generados {len(graficos)} gráficos adicionales")
            return graficos
            
        except Exception as e:
            print(f"❌ Error generando gráficos completos: {e}")
            return []
    
    def generar_barras_dimensiones(self):
        """Generar gráfico de barras por dimensiones"""
        try:
            dimensiones = [
                'calidad_sueno', 'actividad_fisica', 'apoyo_social',
                'satisfaccion_vida', 'manejo_emociones', 'relaciones_familiares',
                'autopercepcion_salud'
            ]
            
            promedios = self.df_encuestas[dimensiones].mean()
            nombres = [
                'Calidad Sueño', 'Actividad Física', 'Apoyo Social',
                'Satisfacción Vital', 'Manejo Emocional', 'Relaciones Familiares',
                'Salud General'
            ]
            
            fig, ax = plt.subplots(figsize=(14, 8))
            
            # Colores según nivel
            colores = []
            for valor in promedios:
                if valor >= 8:
                    colores.append('#38a169')  # Verde
                elif valor >= 6:
                    colores.append('#d69e2e')  # Amarillo
                else:
                    colores.append('#e53e3e')  # Rojo
            
            barras = ax.bar(nombres, promedios, color=colores, alpha=0.8, edgecolor='black')
            
            # Agregar valores en barras
            for barra in barras:
                altura = barra.get_height()
                ax.text(barra.get_x() + barra.get_width()/2., altura + 0.1,
                       f'{altura:.1f}', ha='center', va='bottom', fontweight='bold')
            
            ax.set_ylabel('Puntuación Promedio (1-10)', fontweight='bold')
            ax.set_title('Promedios por Dimensión - Todos los Pacientes', fontweight='bold', pad=20)
            ax.set_ylim(0, 11)
            ax.grid(axis='y', alpha=0.3)
            plt.xticks(rotation=45, ha='right')
            plt.tight_layout()
            
            # Guardar
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'barras_dimensiones_{timestamp}.png'
            filepath = f'frontend/static/charts/{filename}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"❌ Error en barras: {e}")
            return None
    
    def generar_distribucion_riesgo(self):
        """Generar gráfico de distribución de riesgo"""
        try:
            distribucion = self.df_encuestas['nivel_riesgo'].value_counts()
            
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
            
            # Gráfico circular
            colores = {'Bajo': '#38a169', 'Medio': '#d69e2e', 'Alto': '#e53e3e'}
            colors = [colores.get(nivel, 'gray') for nivel in distribucion.index]
            
            ax1.pie(distribucion.values, labels=distribucion.index, colors=colors,
                   autopct='%1.1f%%', startangle=90)
            ax1.set_title('Distribución de Niveles de Riesgo', fontweight='bold')
            
            # Histograma de puntuaciones
            ax2.hist(self.df_encuestas['puntuacion_total'], bins=15, alpha=0.7,
                    color='#63b3ed', edgecolor='black')
            promedio = self.df_encuestas['puntuacion_total'].mean()
            ax2.axvline(promedio, color='red', linestyle='--', linewidth=2,
                       label=f'Promedio: {promedio:.1f}')
            ax2.set_xlabel('Puntuación de Bienestar')
            ax2.set_ylabel('Frecuencia')
            ax2.set_title('Distribución de Puntuaciones', fontweight='bold')
            ax2.legend()
            ax2.grid(alpha=0.3)
            
            plt.suptitle('Análisis de Distribución de Bienestar Mental', 
                        fontsize=16, fontweight='bold')
            plt.tight_layout()
            
            # Guardar
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'distribucion_riesgo_{timestamp}.png'
            filepath = f'frontend/static/charts/{filename}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"❌ Error en distribución: {e}")
            return None
    
    def generar_heatmap_correlaciones(self):
        """Generar heatmap de correlaciones"""
        try:
            columnas_numericas = [
                'estres_nivel', 'ansiedad_nivel', 'depresion_nivel',
                'calidad_sueno', 'actividad_fisica', 'apoyo_social',
                'satisfaccion_vida', 'manejo_emociones', 'estres_trabajo',
                'relaciones_familiares', 'autopercepcion_salud', 'puntuacion_total'
            ]
            
            correlacion = self.df_encuestas[columnas_numericas].corr()
            
            fig, ax = plt.subplots(figsize=(12, 10))
            
            # Máscara para mitad superior
            mask = np.triu(np.ones_like(correlacion, dtype=bool))
            
            sns.heatmap(correlacion, mask=mask, annot=True, fmt='.2f',
                       cmap='RdYlBu_r', center=0, square=True, linewidths=0.5,
                       cbar_kws={'label': 'Coeficiente de Correlación'}, ax=ax)
            
            plt.title('Matriz de Correlaciones - Dimensiones de Bienestar Mental',
                     fontsize=16, fontweight='bold', pad=20)
            plt.tight_layout()
            
            # Guardar
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'heatmap_correlaciones_{timestamp}.png'
            filepath = f'frontend/static/charts/{filename}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"❌ Error en heatmap: {e}")
            return None
    
    def generar_tendencias(self):
        """Generar gráfico de tendencias temporales"""
        try:
            # Convertir fecha a datetime
            self.df_encuestas['fecha_encuesta'] = pd.to_datetime(self.df_encuestas['fecha_encuesta'])
            
            # Agrupar por fecha
            tendencias = self.df_encuestas.groupby('fecha_encuesta')['puntuacion_total'].agg(['mean', 'std']).reset_index()
            tendencias = tendencias.sort_values('fecha_encuesta')
            
            fig, ax = plt.subplots(figsize=(14, 8))
            
            # Línea principal
            ax.plot(tendencias['fecha_encuesta'], tendencias['mean'],
                   'o-', linewidth=3, markersize=6, color='#2c5282', label='Promedio')
            
            # Banda de confianza
            ax.fill_between(tendencias['fecha_encuesta'],
                           tendencias['mean'] - tendencias['std'],
                           tendencias['mean'] + tendencias['std'],
                           alpha=0.3, color='#63b3ed', label='Desviación Estándar')
            
            ax.set_xlabel('Fecha', fontweight='bold')
            ax.set_ylabel('Puntuación de Bienestar (0-100)', fontweight='bold')
            ax.set_title('Evolución Temporal del Bienestar Mental', fontweight='bold', pad=20)
            ax.grid(True, alpha=0.3)
            ax.legend()
            
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            # Guardar
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f'tendencias_general_{timestamp}.png'
            filepath = f'frontend/static/charts/{filename}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"❌ Error en tendencias: {e}")
            return None

# Función principal de testing
def main():
    """Función principal para pruebas"""
    print("🚀 Iniciando Sistema Procesador Web")
    
    procesador = SistemaProcesadorWeb()
    
    # Ejemplo de uso
    if len(sys.argv) > 1:
        if sys.argv[1] == "registro":
            # Procesar registro de ejemplo
            datos_registro = {
                'nombres': 'María José',
                'apellidos': 'Estudiante Prueba',
                'edad': '21',
                'genero': 'femenino',
                'programa': 'Psicología',
                'semestre': '6',
                'telefono': '987654321',
                'email': 'maria@ejemplo.com'
            }
            
            paciente_id = procesador.procesar_formulario_registro(datos_registro)
            print(f"✅ Registro procesado: {paciente_id}")
            
        elif sys.argv[1] == "encuesta":
            # Procesar encuesta de ejemplo
            datos_encuesta = {
                'pregunta1': '7',  # estrés
                'pregunta2': '6',  # ansiedad
                'pregunta3': '4',  # depresión
                'pregunta4': '8',  # sueño
                'pregunta5': '6',  # ejercicio
                'pregunta6': '9',  # apoyo social
                'pregunta7': '8',  # satisfacción
                'pregunta8': '7',  # manejo emociones
                'pregunta9': '6',  # estrés trabajo
                'pregunta10': '8', # relaciones familiares
                'pregunta11': '7'  # salud general
            }
            
            resultado = procesador.procesar_formulario_encuesta(datos_encuesta)
            if resultado:
                print(f"✅ Encuesta procesada exitosamente")
                print(f"   📊 {resultado['paciente_id']}: {resultado['puntuacion']}/100")
                print(f"   ⚠️ Riesgo: {resultado['nivel_riesgo']}")
                
        elif sys.argv[1] == "graficos":
            # Generar gráficos completos
            graficos = procesador.generar_graficos_completos()
            print(f"✅ Generados {len(graficos)} gráficos")
            
    else:
        print("📋 Uso: python procesador_formularios.py [registro|encuesta|graficos]")
    
    print("🌐 Sistema listo para procesar formularios web")

if __name__ == "__main__":
    main()