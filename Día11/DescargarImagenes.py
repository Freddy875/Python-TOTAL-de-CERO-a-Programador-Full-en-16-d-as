# ==================================================
# Práctica Web Scraping 1 - Descargar otra imagen
# Objetivo: Extraer la URL de las imágenes del sitio
# del profesor y descargar la imagen de la sección
# "about" en la computadora.
# Requerimiento: Usar select() con ID y etiqueta,
# el atributo src y el contenido binario (content).
# Caso real: una persona necesita guardar la foto de
# perfil de un conferencista para un evento.
# ==================================================

# --------------------------------------------------
# Importación de las bibliotecas
# BeautifulSoup: convierte el HTML en una sopa donde
# se pueden buscar etiquetas.
# requests: hace la petición al sitio web.
# Se instalan con:
# pip install beautifulsoup4 lxml requests
# --------------------------------------------------
from bs4 import BeautifulSoup
import requests

# --------------------------------------------------
# Petición al sitio
# url_sitio: dirección del sitio, sin la barra final
# porque el src de las imágenes ya empieza con "/".
# resultado: respuesta del servidor.
# sopa: HTML del sitio listo para buscar en él.
# --------------------------------------------------
url_sitio = "https://fede-garay.vercel.app"
resultado = requests.get(url_sitio)
sopa = BeautifulSoup(resultado.text, "lxml")

# --------------------------------------------------
# URL de todas las imágenes
# El ciclo for recorre todas las etiquetas img y une
# la dirección del sitio con el atributo src, porque
# el src es una ruta relativa.
# Resultado esperado:
# https://fede-garay.vercel.app/images/federico-garay.png
# https://fede-garay.vercel.app/images/federico-about.jpg
# --------------------------------------------------
print("Imágenes encontradas en el sitio:")

for etiqueta in sopa.select("img"):
    print(url_sitio + etiqueta["src"])

# --------------------------------------------------
# Elegir la imagen de la sección "about"
# "#about img" busca las etiquetas img que están
# dentro del elemento con ID about.
# imagen: primera imagen de esa sección, índice [0].
# url_imagen: dirección completa de la imagen.
# --------------------------------------------------
imagen = sopa.select("#about img")[0]
url_imagen = url_sitio + imagen["src"]
print(f"\nImagen a descargar: {url_imagen}")

# --------------------------------------------------
# Descargar la imagen
# nombre: nombre del archivo que escribe el usuario.
# Se agrega .jpg porque es el formato de esta imagen
# (la que descargó el profesor es .png).
# respuesta_imagen: contenido binario de la imagen.
# foto: archivo abierto en modo "wb" (write binary),
# porque una imagen no es texto.
# Resultado esperado: si el usuario escribe foto_about,
# imprime:
# Imagen guardada como foto_about.jpg
# --------------------------------------------------
nombre = input("Escribe el nombre para guardar la imagen (sin .jpg): ") + ".jpg"

respuesta_imagen = requests.get(url_imagen).content

foto = open(nombre, "wb")
foto.write(respuesta_imagen)
foto.close()

print(f"Imagen guardada como {nombre}")