import sqlite3
import os
from flask import Flask, render_template

app = Flask(__name__)

# Función para conectar con tu base de datos "restaurante bd" [cite: 49, 121]
def get_db_connection():
    # Buscamos la ruta de la carpeta 'database' en tu proyecto [cite: 58-60]
    base_dir = os.path.abspath(os.path.dirname(__file__))
    db_path = os.path.join(base_dir, 'database', 'restaurante bd')
    
    conn = sqlite3.connect(db_path)
    # Esto es vital para que plato['nombre_plato'] funcione en el HTML [cite: 54]
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    
    # 1. Obtenemos la información del restaurante para el Hero y Header [cite: 70-75]
    restaurante = conn.execute('SELECT * FROM restaurante LIMIT 1').fetchone()
    
    # 2. Consultamos TODOS los platos para que no falte ninguno en el menú [cite: 25, 46, 77]
    # Quitamos el filtro de fecha fija para que aparezcan los 7 platos juntos
    menu = conn.execute('SELECT * FROM menu_almuerzo ORDER BY fecha DESC').fetchall()
    
    conn.close()
    
    # Enviamos los datos a tu index.html [cite: 24, 54]
    return render_template('index.html', restaurante=restaurante, menu=menu)

if __name__ == '__main__':
    # Ejecución local para probar en tu PC
    app.run(debug=True)