import os
import json
import csv
glob_path = os.path.join('datos', 'encuestas', '*.json')
csv_path = os.path.join('datos', 'procesados', 'encuestas.csv')

# Definir los campos que debe tener el CSV
CAMPOS = [
    'id_paciente', 'fecha_encuesta', 'puntuacion_total', 'nivel_riesgo',
    'respuestas', 'comentarios'
]

def migrar_json_a_csv():
    archivos = [f for f in glob.glob(glob_path)]
    encuestas = []
    claves_vistas = set()
    for archivo in archivos:
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                data = json.load(f)
            clave = (data.get('id_paciente',''), data.get('fecha_encuesta',''))
            if clave not in claves_vistas:
                fila = {campo: data.get(campo, '') for campo in CAMPOS}
                # Si respuestas es dict/list, convertir a string
                if isinstance(fila['respuestas'], (dict, list)):
                    fila['respuestas'] = json.dumps(fila['respuestas'], ensure_ascii=False)
                encuestas.append(fila)
                claves_vistas.add(clave)
        except Exception as e:
            print(f"Error leyendo {archivo}: {e}")
    # Escribir CSV
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()
        writer.writerows(encuestas)
    print(f"✅ Migradas {len(encuestas)} encuestas a {csv_path}")

if __name__ == "__main__":
    migrar_json_a_csv()
