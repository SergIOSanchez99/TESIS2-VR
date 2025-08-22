from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
import json
import os
from datetime import datetime
from modules.usuarios import cargar_pacientes, guardar_pacientes, registrar_resultado, obtener_historial

app = Flask(__name__)
app.secret_key = 'rehavr_secret_key_2024'
CORS(app)

# Configuración de rutas
RUTA_PACIENTES = os.path.join("data", "pacientes", "pacientes.json")
RUTA_HISTORIAL = os.path.join("data", "pacientes", "historial")

@app.route('/')
def index():
    """Página principal"""
    return render_template('index.html')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    """Página de registro de pacientes"""
    if request.method == 'POST':
        data = request.get_json()
        nombre = data.get('nombre', '').strip()
        edad = data.get('edad', '').strip()
        
        if not nombre or not edad:
            return jsonify({'error': 'Completa todos los campos'}), 400
        
        pacientes = cargar_pacientes()
        for p in pacientes:
            if p["nombre"].lower() == nombre.lower() and p["edad"] == edad:
                return jsonify({'error': 'Ya existe un paciente con ese nombre y edad'}), 400
        
        paciente = {"nombre": nombre, "edad": edad}
        pacientes.append(paciente)
        guardar_pacientes(pacientes)
        
        session['paciente'] = paciente
        return jsonify({'success': True, 'message': 'Registro exitoso'})
    
    return render_template('registro.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Página de inicio de sesión"""
    if request.method == 'POST':
        data = request.get_json()
        nombre = data.get('nombre', '').strip()
        edad = data.get('edad', '').strip()
        
        pacientes = cargar_pacientes()
        for p in pacientes:
            if p["nombre"].lower() == nombre.lower() and p["edad"] == edad:
                session['paciente'] = p
                return jsonify({'success': True, 'message': f'Bienvenido/a, {nombre}!'})
        
        return jsonify({'error': 'Paciente no encontrado'}), 404
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard del paciente"""
    if 'paciente' not in session:
        return redirect(url_for('index'))
    
    paciente = session['paciente']
    historial = obtener_historial(paciente)
    
    return render_template('dashboard.html', paciente=paciente, historial=historial)

@app.route('/ejercicio/<int:nivel>')
def ejercicio(nivel):
    """Página de ejercicio"""
    if 'paciente' not in session:
        return redirect(url_for('index'))
    
    paciente = session['paciente']
    return render_template('ejercicio.html', paciente=paciente, nivel=nivel)

@app.route('/api/registrar_resultado', methods=['POST'])
def api_registrar_resultado():
    """API para registrar resultado de ejercicio"""
    if 'paciente' not in session:
        return jsonify({'error': 'No hay sesión activa'}), 401
    
    data = request.get_json()
    nivel = data.get('nivel')
    exito = data.get('exito', False)
    
    paciente = session['paciente']
    registrar_resultado(paciente, f"Ejercicio nivel {nivel}", exito)
    
    return jsonify({'success': True})

@app.route('/api/historial')
def api_historial():
    """API para obtener historial del paciente"""
    if 'paciente' not in session:
        return jsonify({'error': 'No hay sesión activa'}), 401
    
    paciente = session['paciente']
    historial = obtener_historial(paciente)
    
    return jsonify({'historial': historial})

@app.route('/logout')
def logout():
    """Cerrar sesión"""
    session.pop('paciente', None)
    return redirect(url_for('index'))

@app.route('/terapia_ocupacional')
def terapia_ocupacional():
    """Página de terapia ocupacional"""
    if 'paciente' not in session:
        return redirect(url_for('index'))
    
    paciente = session['paciente']
    return render_template('terapia_ocupacional.html', paciente=paciente)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000) 