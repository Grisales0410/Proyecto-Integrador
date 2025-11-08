from flask import Flask, request, jsonify
from procesador_formularios import SistemaProcesadorWeb
from flask_cors import CORS
import pandas as pd
import os


app = Flask(__name__)
CORS(app)
procesador = SistemaProcesadorWeb()

@app.route('/api/encuesta', methods=['POST'])
def registrar_encuesta():
    datos = request.json
    paciente_id = datos.get('id_paciente')
    try:
        resultado = procesador.procesar_formulario_encuesta(datos, paciente_id)
        if resultado:
            return jsonify({
                'success': True,
                'message': 'Encuesta guardada correctamente',
                'resultado': resultado
            })
        else:
            return jsonify({
                'success': False,
                'message': 'No se pudo registrar la encuesta'
            }), 500
    except Exception as e:
        import traceback
        print('❌ Error en registrar_encuesta:', e)
        traceback.print_exc()
        return jsonify({
            'success': False,
            'message': f'Error interno: {str(e)}'
        }), 500

@app.route('/api/registro', methods=['POST'])
def registrar_paciente():
    datos = request.json
    paciente_id = procesador.procesar_formulario_registro(datos)
    if paciente_id:
        return jsonify({'success': True, 'paciente_id': paciente_id})
    else:
        return jsonify({'success': False, 'error': 'No se pudo registrar el paciente'}), 500

@app.route('/api/pacientes', methods=['GET'])
def obtener_pacientes():
        base_dir = os.path.dirname(os.path.abspath(__file__))
        path = os.path.join(base_dir, 'datos', 'procesados', 'pacientes.csv')
        if os.path.exists(path):
            df = pd.read_csv(path)
            df = df.fillna('')  # Reemplaza NaN por string vacío
            return jsonify(df.to_dict(orient='records'))
        else:
            return jsonify([])

@app.route('/api/encuestas', methods=['GET'])
def obtener_encuestas():
    # Usar la misma base_dir que en /api/pacientes para localizar el CSV
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base_dir, 'datos', 'procesados', 'encuestas.csv')
    if os.path.exists(path):
        try:
            df = pd.read_csv(path)
            df = df.fillna('')
            return jsonify(df.to_dict(orient='records'))
        except Exception as e:
            print('⚠️ Error leyendo encuestas CSV:', e)
            return jsonify([]), 500
    else:
        # Si el archivo no existe devolver lista vacía para mantener compatibilidad
        print(f'ℹ️ Archivo no encontrado: {path}')
        return jsonify([])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=9001, debug=True)
