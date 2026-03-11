import os
import requests
from datetime import datetime, date
from flask import Flask, render_template, request

# Configuración de la aplicación Flask
app = Flask(__name__)

# NASA API Configuración
# Se obtiene la API KEY de variables de entorno, por defecto DEMO_KEY
NASA_KEY = os.environ.get("NASA_KEY", "35BdjaoQUBmAcWoXdgLLNwDfIkfkQCqXIHh6HEaJ")
NASA_API_URL = "https://api.nasa.gov/planetary/apod"

# Rango de fechas permitido por NASA APOD
MIN_DATE = "1995-06-16"

def get_apod_data(target_date):
    """
    Consulta la API de NASA APOD para una fecha específica.
    """
    params = {
        "api_key": NASA_KEY,
        "date": target_date
    }
    try:
        response = requests.get(NASA_API_URL, params=params)
        response.raise_for_status()
        return response.json(), None
    except requests.exceptions.HTTPError as e:
        if response.status_code == 429:
            return None, "Has excedido el límite de peticiones de la API NASA. (Límite de DEMO_KEY superado)"
        return None, f"Error HTTP de la NASA: {e}"
    except requests.exceptions.RequestException as e:
        print(f"Error al consultar la API de NASA: {e}")
        return None, "Error de conexión con los servidores de NASA."

@app.route('/')
def index():
    # Obtener fecha de los parámetros GET, por defecto la de hoy
    selected_date_str = request.args.get('date')
    
    # Validar formato de fecha o usar hoy si es inválida/ausente
    today = date.today()
    min_date = datetime.strptime(MIN_DATE, "%Y-%m-%d").date()
    
    try:
        if selected_date_str:
            selected_date = datetime.strptime(selected_date_str, "%Y-%m-%d").date()
        else:
            selected_date = today
    except ValueError:
        selected_date = today

    # Asegurar que la fecha esté en el rango permitido
    if selected_date < min_date:
        selected_date = min_date
    elif selected_date > today:
        selected_date = today

    selected_date_str = selected_date.strftime("%Y-%m-%d")
    
    # Obtener datos de la API
    data, error_msg = get_apod_data(selected_date_str)
    
    if error_msg:
        return render_template('error.html', error_message=error_msg), 200

    # Calcular fechas de navegación
    from datetime import timedelta
    prev_date = (selected_date - timedelta(days=1))
    if prev_date < min_date:
        prev_date = min_date
    
    next_date = (selected_date + timedelta(days=1))
    if next_date > today:
        next_date = today

    # Pasar datos a la plantilla
    return render_template(
        'index.html',
        data=data,
        selected_date=selected_date_str,
        today=today.strftime("%Y-%m-%d"),
        min_date=MIN_DATE,
        prev_date=prev_date.strftime("%Y-%m-%d"),
        next_date=next_date.strftime("%Y-%m-%d")
    )

if __name__ == '__main__':
    # Ejecución del servidor en modo debug
    app.run(debug=True, port=5000)
