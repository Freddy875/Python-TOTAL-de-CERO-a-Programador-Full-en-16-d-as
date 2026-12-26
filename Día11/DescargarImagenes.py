# ==================================================
# Práctica Web Scraping 1 - Descargar imágenes
# Objetivo: Mostrar las imágenes del sitio del
# profesor y descargar la que el usuario elija con
# un número.
# Requerimiento: Usar select(), el atributo src y el
# contenido binario (content) de la imagen.
# Caso real: una persona necesita guardar la foto de
# perfil de un conferencista para un evento.
# ==================================================

# --------------------------------------------------
# Importación de las bibliotecas
# os: permite obtener la carpeta de este programa.
# BeautifulSoup: convierte el HTML en una sopa donde
# se pueden buscar etiquetas.
# requests: hace la petición al sitio web.
# Se instalan con:
# pip install beautifulsoup4 lxml requests
# (os ya viene incluido en Python)
# --------------------------------------------------
import os
from bs4 import BeautifulSoup
import requests

# --------------------------------------------------
# Carpeta de descarga
# carpeta_actual: carpeta donde está guardado este
# programa (por ejemplo, Día11). Así la imagen se
# guarda ahí y no en la carpeta de la terminal.
# --------------------------------------------------
carpeta_actual = os.path.dirname(os.path.abspath(__file__))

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
# Lista de imágenes
# urls: guarda la URL completa de cada imagen.
# opciones: guarda los números que se pueden elegir.
# El ciclo for recorre las etiquetas img y une la
# dirección del sitio con el atributo src, porque el
# src es una ruta relativa. enumerate() da el índice,
# y se le suma 1 para empezar a contar desde 1.
# Resultado esperado:
# 1. https://fede-garay.vercel.app/images/federico-garay.png
# 2. https://fede-garay.vercel.app/images/federico-about.jpg
# --------------------------------------------------
urls = []
opciones = []

print("Imágenes encontradas en el sitio:")

for indice, etiqueta in enumerate(sopa.select("img")):
    url_imagen = url_sitio + etiqueta["src"]
    urls.append(url_imagen)
    opciones.append(str(indice + 1))
    print(f"{indice + 1}. {url_imagen}")

# --------------------------------------------------
# Elegir la imagen
# eleccion: número que escribe el usuario.
# El ciclo while vuelve a preguntar mientras el
# número no esté en la lista de opciones.
# url_elegida: se resta 1 porque las listas empiezan
# en el índice 0.
# --------------------------------------------------
eleccion = input(f"\n¿Qué imagen quieres guardar? ({' o '.join(opciones)}): ")

while eleccion not in opciones:
    eleccion = input(f"Opción no válida. Elige {' o '.join(opciones)}: ")

url_elegida = urls[int(eleccion) - 1]

# --------------------------------------------------
# Descargar la imagen
# nombre: última parte de la URL. split("/") la
# separa en cada barra y [-1] toma el último trozo,
# que ya incluye la extensión (.png o .jpg).
# ruta: carpeta del programa + nombre de la imagen.
# respuesta_imagen: contenido binario de la imagen.
# foto: archivo abierto en modo "wb" (write binary),
# porque una imagen no es texto.
# Resultado esperado: si el usuario elige 2, imprime:
# Imagen guardada como federico-about.jpg
# En la carpeta: (ruta de la carpeta del programa)
# --------------------------------------------------
nombre = url_elegida.split("/")[-1]
ruta = os.path.join(carpeta_actual, nombre)

respuesta_imagen = requests.get(url_elegida).content

foto = open(ruta, "wb")
foto.write(respuesta_imagen)
foto.close()

print(f"\nImagen guardada como {nombre}")
print(f"En la carpeta: {carpeta_actual}")