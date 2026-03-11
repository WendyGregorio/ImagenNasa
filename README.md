# NASA Astronomy Picture of the Day (APOD) - Flask App

## Descripción

Aplicación web desarrollada con **Python y Flask** que consume la API **Astronomy Picture of the Day (APOD)** de la NASA.
La aplicación muestra la imagen o el video astronómico del día junto con su título, fecha y explicación oficial, además de permitir navegar entre diferentes fechas para consultar contenido anterior.

---

## Requisitos

Antes de ejecutar el proyecto se necesita:

* Python 3.8 o superior
* pip
* Conexión a internet
* API Key gratuita de NASA

---

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/tu-usuario/nasa-apod-flask.git
```

2. Entrar a la carpeta del proyecto:

```bash
cd nasa-apod-flask
```

3. Instalar las dependencias necesarias:

```bash
pip install flask requests
```

---

## Cómo obtener una API Key gratuita de NASA

1. Ir al sitio oficial:
   https://api.nasa.gov

2. Buscar la sección **Generate API Key**.

3. Llenar el formulario con:

* Nombre
* Correo electrónico

4. NASA enviará una **API Key gratuita** a tu correo electrónico.

---

## Configuración de la API Key

La aplicación utiliza una variable de entorno para guardar la API key.

### En Windows

```bash
set NASA_KEY=tu_api_key
```

### En Linux / Mac

```bash
export NASA_KEY=tu_api_key
```

---

## Ejecución

Para iniciar la aplicación ejecutar:

```bash
python apod.py
```

Después abrir el navegador en:

```
http://localhost:5000
```

---

## Uso

1. Al abrir la aplicación se mostrará el **contenido astronómico del día** (puede ser una imagen o un video).
2. Se puede consultar la explicación oficial proporcionada por NASA.
3. Es posible navegar entre diferentes fechas para visualizar imágenes o videos astronómicos anteriores.
4. Si el contenido es un video, se mostrará un reproductor incrustado automáticamente.

---

## Tecnologías utilizadas

* Python
* Flask
* Requests
* HTML5 (Soporte para video embebido)
* CSS
* API NASA APOD

---

## Despliegue en Vercel

Esta aplicación está configurada para ser desplegada en **Vercel** de forma sencilla:

1. Asegúrate de que el repositorio tenga los archivos `vercel.json` y `requirements.txt`.
2. Conecta tu repositorio de GitHub a Vercel.
3. En la configuración del proyecto en Vercel, agrega la variable de entorno:
   * **NASA_KEY**: `tu_api_key_de_nasa`
4. ¡Vercel detectará automáticamente la configuración y desplegará la app!

---

## Autor

Proyecto académico desarrollado como práctica de **consumo de APIs REST utilizando Flask**.
