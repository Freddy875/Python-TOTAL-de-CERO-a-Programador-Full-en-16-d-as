# ==================================================
# Práctica Web Scraping 2 - Imágenes de la NASA
# Objetivo: Mostrar las últimas imágenes astronómicas
# del día (APOD) con su título y su URL, y descargar
# la que el usuario elija con un número.
# Requerimiento: Usar select() con etiquetas y clases,
# el atributo src y el contenido binario (content).
# Caso real: un maestro busca una foto del universo
# para su clase de ciencias.
# ==================================================

# --------------------------------------------------
# Importación de las bibliotecas
# os: permite obtener la carpeta de este programa.
# BeautifulSoup: convierte el HTML en una sopa donde
# se pueden buscar etiquetas.
# requests: hace la petición al sitio web.
# --------------------------------------------------
import os
from bs4 import BeautifulSoup
import requests

# --------------------------------------------------
# Carpeta de descarga
# carpeta_actual: carpeta donde está guardado este
# programa. La imagen se guarda ahí.
# --------------------------------------------------
carpeta_actual = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------
# Petición al sitio
# url_sitio: archivo de la imagen astronómica del día.
# resultado: respuesta del servidor. Si status_code
# es 200, la petición fue exitosa.
# sopa: HTML del sitio listo para buscar en él.
# --------------------------------------------------
url_sitio = "https://science.nasa.gov/apod/archive/"
resultado = requests.get(url_sitio)
print(f"Respuesta del sitio: {resultado.status_code}")
sopa = BeautifulSoup(resultado.text, "lxml")

# --------------------------------------------------
# Lista de imágenes
# urls: guarda la URL de cada imagen.
# opciones: guarda los números que se pueden elegir.
# publicaciones: bloques de la página que tienen una
# imagen y su título. El punto en
# ".hds-content-item" busca por clase, igual que el
# "#" busca por ID. Así no se incluyen los logos.
# El ciclo for obtiene de cada publicación:
# titulo: texto del enlace. strip() quita los espacios
# de los extremos.
# url_imagen: atributo src. Aquí ya es una URL
# completa, no hay que unirla con la del sitio.
# split("?")[0] quita lo que va después del "?", que
# pide la imagen en miniatura (300 px de ancho).
# Resultado esperado (cambia cada día), por ejemplo:
# 2. APOD: 2026 December 25 – Star Forming Region S106...
#    https://assets.science.nasa.gov/.../winter_sh2106.jpg
# --------------------------------------------------
urls = []
opciones = []
publicaciones = sopa.select(".hds-content-item")

print("\n====== IMÁGENES ASTRONÓMICAS DE LA NASA ======")

for publicacion in publicaciones:
    imagenes = publicacion.select("img")

    # Algunos días se publica un video: si no hay
    # imagen, no se agrega a la lista
    if len(imagenes) > 0:
        titulo = publicacion.select(".hds-content-item-heading")[0].get_text().strip()
        url_imagen = imagenes[0]["src"].split("?")[0]
        urls.append(url_imagen)
        opciones.append(str(len(urls)))
        print(f"\n{len(urls)}. {titulo}")
        print(f"   {url_imagen}")

# --------------------------------------------------
# Elegir y descargar la imagen
# Si la lista está vacía, se avisa al usuario.
# eleccion: número que escribe el usuario. El ciclo
# while vuelve a preguntar si no está en opciones.
# url_elegida: se resta 1 porque las listas empiezan
# en el índice 0.
# nombre: última parte de la URL, con su extensión.
# ruta: carpeta del programa + nombre de la imagen.
# respuesta_imagen: contenido binario de la imagen.
# foto: archivo abierto en modo "wb" (write binary),
# porque una imagen no es texto.
# Resultado esperado: si el usuario elige la imagen
# del ejemplo anterior, imprime:
# Imagen guardada como winter_sh2106.jpg
# En la carpeta: (ruta de la carpeta del programa)
# --------------------------------------------------
if len(urls) == 0:
    print("No se encontraron imágenes. Revisa la respuesta del sitio.")
else:
    eleccion = input(f"\n¿Qué imagen quieres guardar? (1 a {len(urls)}): ")

    while eleccion not in opciones:
        eleccion = input(f"Opción no válida. Elige un número del 1 al {len(urls)}: ")

    url_elegida = urls[int(eleccion) - 1]
    nombre = url_elegida.split("/")[-1]
    ruta = os.path.join(carpeta_actual, nombre)

    respuesta_imagen = requests.get(url_elegida).content

    foto = open(ruta, "wb")
    foto.write(respuesta_imagen)
    foto.close()

    print(f"\nImagen guardada como {nombre}")
    print(f"En la carpeta: {carpeta_actual}")