import os
import requests

NASA_KEY = os.environ.get("NASA_KEY", "35BdjaoQUBmAcWoXdgLLNwDfIkfkQCqXIHh6HEaJ")
NASA_API_URL = "https://api.nasa.gov/planetary/apod"

def test_connection():
    params = {
        "api_key": NASA_KEY
    }
    print(f"Probando conexión a NASA API con llave: {NASA_KEY}")
    try:
        response = requests.get(NASA_API_URL, params=params)
        print(f"Status Code: {response.status_code}")
        if response.status_code != 200:
            print(f"Error Response: {response.text}")
        else:
            print("Conexión exitosa!")
            data = response.json()
            print(f"Media Type: {data.get('media_type')}")
            print(f"URL: {data.get('url')}")
            print(f"JSON completo: {data}")
    except Exception as e:
        print(f"Error de excepción: {e}")

if __name__ == "__main__":
    test_connection()
