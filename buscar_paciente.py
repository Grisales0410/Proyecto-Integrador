#!/usr/bin/env python3
"""
Script para buscar y visualizar información de pacientes registrados
"""

import os
import json
import glob
from datetime import datetime

def buscar_paciente(nombre_buscar):
    """Busca un paciente por nombre"""
    archivos = glob.glob('datos/pacientes/*.json')
    archivos.sort(key=os.path.getmtime, reverse=True)
    
    print(f"🔍 Buscando paciente: {nombre_buscar}")
    print(f"📁 Total de registros encontrados: {len(archivos)}")
    print("=" * 50)
    
    encontrados = []
    
    for archivo in archivos:
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
            nombre_completo = f"{data['nombres']} {data['apellidos']}".lower()
            
            if nombre_buscar.lower() in nombre_completo:
                encontrados.append((archivo, data))
                
        except Exception as e:
            print(f"❌ Error al leer {archivo}: {e}")
    
    if encontrados:
        print(f"✅ Encontrados {len(encontrados)} paciente(s):")
        print()
        
        for i, (archivo, data) in enumerate(encontrados, 1):
            print(f"👤 PACIENTE {i}:")
            print(f"   📄 Archivo: {archivo}")
            print(f"   🆔 ID: {data['id_paciente']}")
            print(f"   👤 Nombre: {data['nombres']} {data['apellidos']}")
            print(f"   🎂 Edad: {data['edad']} años")
            print(f"   ⚧ Género: {data['genero']}")
            print(f"   🎓 Programa: {data['programa_academico']}")
            print(f"   📚 Semestre: {data['semestre']}")
            print(f"   📞 Teléfono: {data['telefono']}")
            print(f"   📧 Email: {data['email']}")
            
            # Formatear fecha
            try:
                fecha_obj = datetime.fromisoformat(data['fecha_registro'].replace('Z', '+00:00'))
                fecha_formateada = fecha_obj.strftime("%d/%m/%Y a las %H:%M:%S")
                print(f"   📅 Registrado: {fecha_formateada}")
            except:
                print(f"   📅 Registrado: {data['fecha_registro']}")
            
            print("-" * 40)
    else:
        print(f"❌ No se encontró ningún paciente con el nombre: {nombre_buscar}")
    
    return encontrados

def listar_ultimos_registros(cantidad=5):
    """Lista los últimos registros"""
    archivos = glob.glob('datos/pacientes/*.json')
    archivos.sort(key=os.path.getmtime, reverse=True)
    
    print(f"📋 Últimos {cantidad} registros:")
    print("=" * 50)
    
    for i, archivo in enumerate(archivos[:cantidad], 1):
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            fecha_mod = datetime.fromtimestamp(os.path.getmtime(archivo))
            
            print(f"{i}. {data['nombres']} {data['apellidos']} ({data['id_paciente']})")
            print(f"   📧 {data['email']} | 🎓 {data['programa_academico']}")
            print(f"   📅 Modificado: {fecha_mod.strftime('%d/%m/%Y %H:%M:%S')}")
            print()
            
        except Exception as e:
            print(f"❌ Error al leer {archivo}: {e}")

if __name__ == "__main__":
    print("🏥 SISTEMA DE BÚSQUEDA DE PACIENTES")
    print("=" * 50)
    
    # Buscar Joan Caballero
    encontrados = buscar_paciente("Joan Caballero")
    
    print()
    print("=" * 50)
    
    # Mostrar últimos registros
    listar_ultimos_registros()