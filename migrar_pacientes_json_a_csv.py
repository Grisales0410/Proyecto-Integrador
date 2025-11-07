import os
import json
import csv
glob_path = os.path.join('datos', 'pacientes', '*.json')
csv_path = os.path.join('datos', 'procesados', 'pacientes.csv')

# Definir los campos que debe tener el CSV
CAMPOS = [
    'id_paciente', 'nombres', 'apellidos', 'edad', 'genero',
    'programa_academico', 'semestre', 'telefono', 'email', 'fecha_registro'
]

def migrar_json_a_csv():
    archivos = [f for f in glob.glob(glob_path)]
    pacientes = []
    ids_vistos = set()
    for archivo in archivos:
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                data = json.load(f)
            # Solo agregar si no está repetido
            if data['id_paciente'] not in ids_vistos:
                pacientes.append({campo: data.get(campo, '') for campo in CAMPOS})
                ids_vistos.add(data['id_paciente'])
        except Exception as e:
            print(f"Error leyendo {archivo}: {e}")
    # Escribir CSV
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(pacientes)
    print(f"✅ Migrados {len(pacientes)} pacientes a {csv_path}")

if __name__ == "__main__":
    migrar_json_a_csv()
