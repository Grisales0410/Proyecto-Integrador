#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de Datos de Ejemplo y Gráficos para la Plataforma de Bienestar Mental
Usando exclusivamente pandas, matplotlib, seaborn, numpy
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
import json
import os
from pathlib import Path

class GeneradorDatosVisualizaciones:
    """Genera datos de ejemplo y visualizaciones para demostrar el sistema"""
    
    def __init__(self):
        """Inicializar el generador"""
        self.setup_matplotlib()
        self.crear_directorios()
        
    def setup_matplotlib(self):
        """Configurar matplotlib para gráficos de alta calidad"""
        plt.style.use('seaborn-v0_8-darkgrid')
        plt.rcParams['figure.figsize'] = (12, 8)
        plt.rcParams['figure.dpi'] = 300
        plt.rcParams['savefig.bbox'] = 'tight'
        plt.rcParams['savefig.facecolor'] = 'white'
        plt.rcParams['font.size'] = 12
        plt.rcParams['axes.titlesize'] = 16
        plt.rcParams['axes.labelsize'] = 14
        plt.rcParams['legend.fontsize'] = 12
        
        # Configurar paleta de colores
        self.colores = {
            'primario': '#2c5282',
            'secundario': '#3182ce',
            'acento': '#63b3ed',
            'exito': '#38a169',
            'advertencia': '#d69e2e',
            'peligro': '#e53e3e'
        }
        
    def crear_directorios(self):
        """Crear directorios necesarios"""
        directories = [
            'datos/pacientes',
            'datos/encuestas', 
            'datos/procesados',
            'frontend/static/charts',
            'frontend/static/reports'
        ]
        
        for directory in directories:
            Path(directory).mkdir(parents=True, exist_ok=True)
            
    def generar_datos_ejemplo(self):
        """Generar datos de ejemplo para demostración"""
        print("Generando datos de ejemplo...")

        # Generar datos de pacientes
        pacientes_data = []
        for i in range(1, 21):  # 20 pacientes de ejemplo
            paciente = {
                'id_paciente': f'PAC{i:03d}',
                'nombres': f'Paciente{i}',
                'apellidos': f'Ejemplo{i}',
                'edad': int(np.random.randint(18, 25)),
                'genero': str(np.random.choice(['masculino', 'femenino', 'otro'])),
                'programa_academico': str(np.random.choice([
                    'Ingeniería de Software', 'Psicología', 'Administración',
                    'Medicina', 'Derecho', 'Arquitectura'
                ])),
                'semestre': int(np.random.randint(1, 10)),
                'fecha_registro': (datetime.now() - timedelta(days=int(np.random.randint(1, 90)))).isoformat()
            }
            pacientes_data.append(paciente)

            # Guardar registro individual
            with open(f'datos/pacientes/registro_{paciente["id_paciente"]}.json', 'w', encoding='utf-8') as f:
                json.dump(paciente, f, ensure_ascii=False, indent=2)

        # Crear DataFrame de pacientes
        df_pacientes = pd.DataFrame(pacientes_data)
        df_pacientes.to_csv('datos/procesados/pacientes.csv', index=False, encoding='utf-8')

        # Generar datos de encuestas
        encuestas_data = []
        for paciente in pacientes_data:
            # Cada paciente tiene entre 1-5 encuestas
            num_encuestas = int(np.random.randint(1, 6))

            for j in range(num_encuestas):
                fecha_encuesta = datetime.fromisoformat(paciente['fecha_registro']) + timedelta(days=j * 14)

                encuesta = {
                    'id_paciente': paciente['id_paciente'],
                    'fecha_encuesta': fecha_encuesta.isoformat(),
                    'estres_nivel': int(np.random.randint(1, 11)),
                    'ansiedad_nivel': int(np.random.randint(1, 11)),
                    'depresion_nivel': int(np.random.randint(1, 11)),
                    'calidad_sueno': int(np.random.randint(1, 11)),
                    'actividad_fisica': int(np.random.randint(1, 11)),
                    'apoyo_social': int(np.random.randint(1, 11)),
                    'satisfaccion_vida': int(np.random.randint(1, 11)),
                    'manejo_emociones': int(np.random.randint(1, 11)),
                    'estres_trabajo': int(np.random.randint(1, 11)),
                    'relaciones_familiares': int(np.random.randint(1, 11)),
                    'autopercepcion_salud': int(np.random.randint(1, 11))
                }

                # Calcular puntuación total
                encuesta['puntuacion_total'] = self.calcular_puntuacion_bienestar(encuesta)
                encuesta['nivel_riesgo'] = self.determinar_nivel_riesgo(encuesta['puntuacion_total'])

                encuestas_data.append(encuesta)

                # Guardar encuesta individual
                filename = f'encuesta_{paciente["id_paciente"]}_{fecha_encuesta.strftime("%Y%m%d")}.json'
                with open(f'datos/encuestas/{filename}', 'w', encoding='utf-8') as f:
                    json.dump(encuesta, f, ensure_ascii=False, indent=2)

        # Crear DataFrame de encuestas
        df_encuestas = pd.DataFrame(encuestas_data)
        df_encuestas.to_csv('datos/procesados/encuestas.csv', index=False, encoding='utf-8')

        print(f"Generados {len(pacientes_data)} pacientes y {len(encuestas_data)} encuestas")
        return df_pacientes, df_encuestas
    
    def calcular_puntuacion_bienestar(self, encuesta):
        """Calcular puntuación de bienestar usando algoritmo ponderado"""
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
        
        score = 50  # Base neutral
        
        for key, peso in pesos.items():
            if key in encuesta:
                score += encuesta[key] * peso
        
        return max(0, min(100, round(score)))
    
    def determinar_nivel_riesgo(self, puntuacion):
        """Determinar nivel de riesgo basado en puntuación"""
        if puntuacion >= 70:
            return 'Bajo'
        elif puntuacion >= 50:
            return 'Medio'
        else:
            return 'Alto'
    
    def generar_grafico_radar_individual(self, paciente_id, df_encuestas):
        """Generar gráfico radar para un paciente específico"""
        try:
            # Filtrar datos del paciente
            datos_paciente = df_encuestas[df_encuestas['id_paciente'] == paciente_id].iloc[-1]
            
            # Preparar datos para el radar
            dimensiones = {
                'Calidad Sueño': datos_paciente['calidad_sueno'],
                'Actividad Física': datos_paciente['actividad_fisica'],
                'Apoyo Social': datos_paciente['apoyo_social'],
                'Satisfacción Vital': datos_paciente['satisfaccion_vida'],
                'Manejo Emocional': datos_paciente['manejo_emociones'],
                'Relaciones Familiares': datos_paciente['relaciones_familiares'],
                'Salud General': datos_paciente['autopercepcion_salud'],
                'Bajo Estrés': 10 - datos_paciente['estres_nivel']  # Invertir escala
            }
            
            # Configurar el gráfico radar
            fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection='polar'))
            
            # Ángulos para cada dimensión
            angulos = np.linspace(0, 2 * np.pi, len(dimensiones), endpoint=False).tolist()
            angulos += angulos[:1]  # Cerrar el círculo
            
            # Valores
            valores = list(dimensiones.values())
            valores += valores[:1]  # Cerrar el círculo
            
            # Dibujar el radar
            ax.plot(angulos, valores, 'o-', linewidth=3, label=f'Paciente {paciente_id}', 
                color=self.colores['primario'], markersize=8)
            ax.fill(angulos, valores, alpha=0.25, color=self.colores['acento'])
            
            # Configurar etiquetas
            ax.set_xticks(angulos[:-1])
            ax.set_xticklabels(dimensiones.keys(), fontsize=12)
            ax.set_ylim(0, 10)
            ax.set_yticks([2, 4, 6, 8, 10])
            ax.set_yticklabels(['2', '4', '6', '8', '10'])
            ax.grid(True, alpha=0.3)
            
            # Título y estilo
            plt.title(f'Perfil de Bienestar Mental - {paciente_id}', 
                    size=18, fontweight='bold', pad=30)
            
            # Agregar puntuación total
            puntuacion = datos_paciente['puntuacion_total']
            nivel_riesgo = datos_paciente['nivel_riesgo']
            plt.figtext(0.5, 0.02, f'Puntuación Total: {puntuacion}/100 | Nivel de Riesgo: {nivel_riesgo}', 
                    ha='center', fontsize=14, fontweight='bold')
            
            # Guardar
            filename = f'radar_{paciente_id}_{datetime.now().strftime("%Y%m%d")}.png'
            filepath = f'frontend/static/charts/{filename}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"Error generando gráfico radar para {paciente_id}: {e}")
            return None
    
    def generar_grafico_barras_dimensiones(self, df_encuestas):
        """Generar gráfico de barras con promedios por dimensión"""
        try:
            # Calcular promedios por dimensión
            dimensiones = [
                'calidad_sueno', 'actividad_fisica', 'apoyo_social',
                'satisfaccion_vida', 'manejo_emociones', 'relaciones_familiares',
                'autopercepcion_salud'
            ]
            
            promedios = df_encuestas[dimensiones].mean()
            nombres_dimensiones = [
                'Calidad Sueño', 'Actividad Física', 'Apoyo Social',
                'Satisfacción Vital', 'Manejo Emocional', 'Relaciones Familiares',
                'Salud General'
            ]
            
            # Crear gráfico
            fig, ax = plt.subplots(figsize=(14, 8))
            
            # Colores según puntuación
            colores_barras = []
            for valor in promedios:
                if valor >= 8:
                    colores_barras.append(self.colores['exito'])
                elif valor >= 6:
                    colores_barras.append(self.colores['advertencia'])
                else:
                    colores_barras.append(self.colores['peligro'])
            
            barras = ax.bar(nombres_dimensiones, promedios, color=colores_barras, 
                        alpha=0.8, edgecolor='black', linewidth=1.5)
            
            # Agregar valores en las barras
            for barra in barras:
                altura = barra.get_height()
                ax.text(barra.get_x() + barra.get_width()/2., altura + 0.1,
                    f'{altura:.1f}', ha='center', va='bottom', 
                    fontweight='bold', fontsize=12)
            
            # Configuración
            ax.set_ylabel('Puntuación Promedio (1-10)', fontsize=14, fontweight='bold')
            ax.set_title('Promedios por Dimensión de Bienestar - Todos los Pacientes', 
                        fontsize=16, fontweight='bold', pad=20)
            ax.set_ylim(0, 11)
            ax.grid(axis='y', alpha=0.3)
            
            # Rotar etiquetas del eje x
            plt.xticks(rotation=45, ha='right', fontsize=12)
            plt.tight_layout()
            
            # Guardar
            filename = f'barras_dimensiones_{datetime.now().strftime("%Y%m%d")}.png'
            filepath = f'frontend/static/charts/{filename}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"Error generando gráfico de barras: {e}")
            return None
    
    def generar_heatmap_correlaciones(self, df_encuestas):
        """Generar heatmap de correlaciones entre dimensiones"""
        try:
            # Seleccionar columnas numéricas para correlación
            columnas_numericas = [
                'estres_nivel', 'ansiedad_nivel', 'depresion_nivel',
                'calidad_sueno', 'actividad_fisica', 'apoyo_social',
                'satisfaccion_vida', 'manejo_emociones', 'estres_trabajo',
                'relaciones_familiares', 'autopercepcion_salud', 'puntuacion_total'
            ]
            
            # Calcular matriz de correlación
            correlacion = df_encuestas[columnas_numericas].corr()
            
            # Crear heatmap
            fig, ax = plt.subplots(figsize=(12, 10))
            
            # Crear máscara para la mitad superior
            mask = np.triu(np.ones_like(correlacion, dtype=bool))
            
            sns.heatmap(correlacion, 
                    mask=mask,
                    annot=True, 
                    fmt='.2f', 
                    cmap='RdYlBu_r',
                    center=0,
                    square=True,
                    linewidths=0.5,
                    cbar_kws={'label': 'Coeficiente de Correlación'},
                    ax=ax)
            
            plt.title('Matriz de Correlaciones - Dimensiones de Bienestar Mental', 
                    fontsize=16, fontweight='bold', pad=20)
            plt.tight_layout()
            
            # Guardar
            filename = f'heatmap_correlaciones_{datetime.now().strftime("%Y%m%d")}.png'
            filepath = f'frontend/static/charts/{filename}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"Error generando heatmap: {e}")
            return None
    
    def generar_grafico_tendencias(self, df_encuestas, paciente_id=None):
        """Generar gráfico de tendencias temporales"""
        try:
            # Convertir fecha a datetime
            df_encuestas['fecha_encuesta'] = pd.to_datetime(df_encuestas['fecha_encuesta'])
            
            fig, ax = plt.subplots(figsize=(14, 8))
            
            if paciente_id:
                # Tendencias de un paciente específico
                datos_paciente = df_encuestas[df_encuestas['id_paciente'] == paciente_id].sort_values('fecha_encuesta')
                
                if len(datos_paciente) > 1:
                    ax.plot(datos_paciente['fecha_encuesta'], datos_paciente['puntuacion_total'], 
                        'o-', linewidth=3, markersize=8, color=self.colores['primario'],
                        label=f'Paciente {paciente_id}')
                    
                    # Agregar línea de tendencia
                    z = np.polyfit(range(len(datos_paciente)), datos_paciente['puntuacion_total'], 1)
                    p = np.poly1d(z)
                    ax.plot(datos_paciente['fecha_encuesta'], p(range(len(datos_paciente))), 
                        "--", alpha=0.8, color=self.colores['secundario'], linewidth=2,
                        label='Tendencia')
                    
                    titulo = f'Evolución del Bienestar Mental - {paciente_id}'
                else:
                    ax.text(0.5, 0.5, 'Datos insuficientes para mostrar tendencias', 
                        transform=ax.transAxes, ha='center', va='center', fontsize=14)
                    titulo = f'Tendencias - {paciente_id} (Datos insuficientes)'
            else:
                # Tendencias promedio de todos los pacientes
                tendencias_promedio = df_encuestas.groupby('fecha_encuesta')['puntuacion_total'].mean().reset_index()
                tendencias_promedio = tendencias_promedio.sort_values('fecha_encuesta')
                
                ax.plot(tendencias_promedio['fecha_encuesta'], tendencias_promedio['puntuacion_total'], 
                    'o-', linewidth=3, markersize=6, color=self.colores['primario'],
                    label='Promedio General')
                
                # Agregar bandas de confianza
                std_dev = df_encuestas.groupby('fecha_encuesta')['puntuacion_total'].std().reset_index()
                std_dev = std_dev.sort_values('fecha_encuesta')
                
                ax.fill_between(tendencias_promedio['fecha_encuesta'],
                            tendencias_promedio['puntuacion_total'] - std_dev['puntuacion_total'],
                            tendencias_promedio['puntuacion_total'] + std_dev['puntuacion_total'],
                            alpha=0.3, color=self.colores['acento'], label='Desviación Estándar')
                
                titulo = 'Evolución Promedio del Bienestar Mental - Todos los Pacientes'
            
            # Configuración
            ax.set_xlabel('Fecha', fontsize=14, fontweight='bold')
            ax.set_ylabel('Puntuación de Bienestar (0-100)', fontsize=14, fontweight='bold')
            ax.set_title(titulo, fontsize=16, fontweight='bold', pad=20)
            ax.grid(True, alpha=0.3)
            # Llamar a legend solo si hay artistas con label
            handles, labels = ax.get_legend_handles_labels()
            if labels:
                ax.legend(fontsize=12)
            
            # Formatear fechas en eje x
            plt.xticks(rotation=45)
            plt.tight_layout()
            
            # Guardar
            suffix = f'_{paciente_id}' if paciente_id else '_general'
            filename = f'tendencias{suffix}_{datetime.now().strftime("%Y%m%d")}.png'
            filepath = f'frontend/static/charts/{filename}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"Error generando gráfico de tendencias: {e}")
            return None
    
    def generar_distribucion_riesgo(self, df_encuestas):
        """Generar gráfico de distribución de niveles de riesgo"""
        try:
            # Contar distribución de riesgo
            distribucion_riesgo = df_encuestas['nivel_riesgo'].value_counts()
            
            # Crear gráfico de dona
            fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
            
            # Gráfico de dona
            colores_riesgo = {
                'Bajo': self.colores['exito'],
                'Medio': self.colores['advertencia'], 
                'Alto': self.colores['peligro']
            }
            
            colors = [colores_riesgo.get(nivel, '#gray') for nivel in distribucion_riesgo.index]
            
            wedges, texts, autotexts = ax1.pie(distribucion_riesgo.values, 
                                            labels=distribucion_riesgo.index,
                                            colors=colors,
                                            autopct='%1.1f%%',
                                            startangle=90,
                                            pctdistance=0.85)
            
            # Crear dona
            centre_circle = plt.Circle((0,0), 0.70, fc='white')
            ax1.add_artist(centre_circle)
            ax1.set_title('Distribución de Niveles de Riesgo', fontsize=14, fontweight='bold')
            
            # Histograma de puntuaciones
            ax2.hist(df_encuestas['puntuacion_total'], bins=20, alpha=0.7, 
                    color=self.colores['acento'], edgecolor='black')
            ax2.axvline(df_encuestas['puntuacion_total'].mean(), color=self.colores['peligro'], 
                    linestyle='--', linewidth=2, label=f'Promedio: {df_encuestas["puntuacion_total"].mean():.1f}')
            ax2.set_xlabel('Puntuación de Bienestar')
            ax2.set_ylabel('Frecuencia')
            ax2.set_title('Distribución de Puntuaciones')
            ax2.legend()
            ax2.grid(alpha=0.3)
            
            plt.suptitle('Análisis de Distribución de Bienestar Mental', 
                        fontsize=16, fontweight='bold')
            plt.tight_layout()
            
            # Guardar
            filename = f'distribucion_riesgo_{datetime.now().strftime("%Y%m%d")}.png'
            filepath = f'frontend/static/charts/{filename}'
            plt.savefig(filepath, dpi=300, bbox_inches='tight', facecolor='white')
            plt.close()
            
            return f'static/charts/{filename}'
            
        except Exception as e:
            print(f"Error generando gráfico de distribución: {e}")
            return None
    
    def ejecutar_generacion_completa(self):
        """Ejecutar generación completa de datos y visualizaciones"""
        print("Iniciando generación completa de datos y visualizaciones")
        print("=" * 60)

        # Generar datos de ejemplo
        df_pacientes, df_encuestas = self.generar_datos_ejemplo()

        # Generar visualizaciones
        print("\nGenerando visualizaciones...")

        graficos_generados = []

        # 1. Gráfico radar para el primer paciente (si existe)
        try:
            if not df_pacientes.empty:
                primer_id = df_pacientes.iloc[0]['id_paciente']
            else:
                primer_id = 'PAC001'
        except Exception:
            primer_id = 'PAC001'

        radar_path = self.generar_grafico_radar_individual(primer_id, df_encuestas)
        if radar_path:
            graficos_generados.append(('Radar Individual (' + primer_id + ')', radar_path))

        # 2. Gráfico de barras por dimensiones
        barras_path = self.generar_grafico_barras_dimensiones(df_encuestas)
        if barras_path:
            graficos_generados.append(('Barras por Dimensión', barras_path))

        # 3. Heatmap de correlaciones
        heatmap_path = self.generar_heatmap_correlaciones(df_encuestas)
        if heatmap_path:
            graficos_generados.append(('Heatmap Correlaciones', heatmap_path))

        # 4. Tendencias generales
        tendencias_path = self.generar_grafico_tendencias(df_encuestas)
        if tendencias_path:
            graficos_generados.append(('Tendencias Generales', tendencias_path))

        # 4b. Tendencias individuales por paciente
        if not df_pacientes.empty:
            for paciente_id in df_pacientes['id_paciente']:
                tendencias_ind_path = self.generar_grafico_tendencias(df_encuestas, paciente_id=paciente_id)
                if tendencias_ind_path:
                    graficos_generados.append((f'Tendencias Individuales ({paciente_id})', tendencias_ind_path))

        # 5. Distribución de riesgo
        distribucion_path = self.generar_distribucion_riesgo(df_encuestas)
        if distribucion_path:
            graficos_generados.append(('Distribución de Riesgo', distribucion_path))

        # Crear resumen de gráficos
        resumen = {
            'fecha_generacion': datetime.now().isoformat(),
            'total_pacientes': len(df_pacientes),
            'total_encuestas': len(df_encuestas),
            'graficos_generados': [{'nombre': nombre, 'ruta': ruta} for nombre, ruta in graficos_generados]
        }

        Path('frontend/static/reports').mkdir(parents=True, exist_ok=True)
        with open('frontend/static/reports/resumen_graficos.json', 'w', encoding='utf-8') as f:
            json.dump(resumen, f, ensure_ascii=False, indent=2)

        print(f"\nGeneración completa terminada:")
        print(f"   {len(graficos_generados)} gráficos generados")
        print(f"   {len(df_pacientes)} pacientes registrados")
        print(f"   {len(df_encuestas)} encuestas procesadas")

        print(f"\nGráficos disponibles:")
        for nombre, ruta in graficos_generados:
            print(f"   • {nombre}: {ruta}")

        return graficos_generados

def main():
    """Función principal"""
    generador = GeneradorDatosVisualizaciones()
    graficos = generador.ejecutar_generacion_completa()
    
    print(f"\nPara ver los gráficos en la web:")
    print(f"   1. Asegúrate de que el servidor esté ejecutándose")
    print(f"   2. Los gráficos están disponibles en frontend/static/charts/")
    print(f"   3. Los datos están guardados en datos/")

if __name__ == "__main__":
    main()