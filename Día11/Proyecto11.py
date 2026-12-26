# ==================================================
# Proyecto del Día 11 - Libros mejor calificados
# Objetivo: Obtener los títulos de todos los libros
# de Books to Scrape que tienen 4 o 5 estrellas y
# descargar la portada del que el usuario elija con
# un número.
# Requerimiento: Recorrer las 50 páginas del catálogo
# (paginación) y guardar solo los títulos que cumplen
# la condición de las estrellas (filtrado condicional)
# en una sola lista.
# Caso real: una persona quiere recomendar un libro
# bien calificado y necesita la imagen de su portada.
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
# programa. La portada se guarda ahí.
# --------------------------------------------------
carpeta_actual = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------
# Dirección del sitio y listas de resultados
# titulos_4_o_5_estrellas: guarda los títulos de todo
# el sitio.
# urls_portadas: guarda la URL de la portada de cada
# título, en el mismo orden.
# url_sitio: dirección del sitio, para completar las
# URL de las páginas y de las portadas.
# Las listas se crean una sola vez, antes del ciclo; si
# estuvieran adentro, se vaciarían en cada página.
# --------------------------------------------------
url_sitio = "https://books.toscrape.com/"
titulos_4_o_5_estrellas = []
urls_portadas = []

# --------------------------------------------------
# Ver el HTML de un libro con prettify()
# prettify(): método de BeautifulSoup que devuelve el
# HTML como texto ordenado, con una etiqueta por renglón
# y sangría. Solo sirve para leerlo mejor; para buscar
# datos se siguen usando find() y find_all().
# respuesta_ejemplo: respuesta de la página 1.
# sopa_ejemplo: HTML de esa página.
# libro_ejemplo: primer libro. Se usa find() para no
# imprimir toda la página.
# Resultado esperado: el HTML de un libro. Ahí se ven
# los datos que busca el programa:
# <p class="star-rating Three">  las estrellas
# <a ... title="A Light in the Attic">  el título
# <img ... src="../media/...jpg"/>  la portada
# --------------------------------------------------
respuesta_ejemplo = requests.get(f"{url_sitio}catalogue/page-1.html")
sopa_ejemplo = BeautifulSoup(respuesta_ejemplo.content, "lxml")
libro_ejemplo = sopa_ejemplo.find("article", class_="product_pod")

print("====== HTML DE UN LIBRO ======")
print(libro_ejemplo.prettify())

# --------------------------------------------------
# Recorrer las páginas y filtrar los libros
# Primer ciclo for: recorre las páginas. range(1, 51)
# va del 1 al 50, porque el 51 no se incluye.
# url: dirección de cada página. Solo cambia el número.
# respuesta: respuesta del servidor. Se hace una
# petición por página.
# sopa: HTML de la página. Se usa content y no text
# para que los acentos y símbolos se lean bien.
# libros: lista con las etiquetas article de la clase
# product_pod, una por libro (20 por página).
# find_all() devuelve todas las coincidencias y find()
# solo la primera. class_ lleva guion bajo porque class
# es una palabra reservada de Python.
# Segundo ciclo for: revisa cada libro de la página.
# rating: etiqueta p que tiene las estrellas.
# clases_rating: lista con las clases de esa etiqueta,
# por ejemplo ["star-rating", "Four"].
# if: si la lista tiene "Four" o "Five", se guardan el
# título y la portada. Si no, el libro se descarta.
# titulo: atributo title del enlace que está en el h3.
# Ahí viene completo; el texto visible está recortado.
# ruta_portada: atributo src de la imagen. Es una ruta
# relativa que empieza con "../". split("../")[-1] toma
# lo que sigue, para unirlo con la dirección del sitio.
# Resultado esperado:
# Página 1 de 50 revisada. Libros encontrados: 8
# ...
# Página 50 de 50 revisada. Libros encontrados: 375
# --------------------------------------------------
print("Buscando libros de 4 o 5 estrellas. Puede tardar un poco...\n")

for pagina in range(1, 51):
    url = f"{url_sitio}catalogue/page-{pagina}.html"
    respuesta = requests.get(url)
    sopa = BeautifulSoup(respuesta.content, "lxml")

    libros = sopa.find_all("article", class_="product_pod")

    for libro in libros:
        rating = libro.find("p", class_="star-rating")
        clases_rating = rating["class"]

        if "Four" in clases_rating or "Five" in clases_rating:
            titulo = libro.find("h3").find("a")["title"]
            ruta_portada = libro.find("img")["src"].split("../")[-1]
            titulos_4_o_5_estrellas.append(titulo)
            urls_portadas.append(url_sitio + ruta_portada)

    print(f"Página {pagina} de 50 revisada. Libros encontrados: {len(titulos_4_o_5_estrellas)}")

# --------------------------------------------------
# Mostrar la lista completa
# Se imprime una sola vez, cuando ya terminaron las 50
# páginas. El ciclo for muestra un título por renglón.
# enumerate() da el índice, y se le suma 1 para empezar
# a contar desde 1.
# opciones: guarda los números que se pueden elegir.
# Resultado esperado: 375 títulos. Los primeros son:
# 1. Sharp Objects
# 2. Sapiens: A Brief History of Humankind
# 3. The Dirty Little Secrets of Getting Your Dream Job
# --------------------------------------------------
print("\n====== LIBROS CON 4 O 5 ESTRELLAS ======")
opciones = []

for indice, titulo in enumerate(titulos_4_o_5_estrellas):
    opciones.append(str(indice + 1))
    print(f"{indice + 1}. {titulo}")

# --------------------------------------------------
# Elegir el libro
# eleccion: número que escribe el usuario.
# El ciclo while vuelve a preguntar mientras el número
# no esté en la lista de opciones.
# posicion: se resta 1 porque las listas empiezan en el
# índice 0. Sirve para las dos listas, porque el título
# y la portada de un libro están en el mismo lugar.
# --------------------------------------------------
eleccion = input(f"\n¿De qué libro quieres la portada? (1 a {len(opciones)}): ")

while eleccion not in opciones:
    eleccion = input(f"Opción no válida. Elige un número del 1 al {len(opciones)}: ")

posicion = int(eleccion) - 1

# --------------------------------------------------
# Descargar la portada
# nombre: nombre del archivo, con el número elegido.
# ruta: carpeta del programa + nombre de la imagen.
# respuesta_imagen: contenido binario de la imagen.
# foto: archivo abierto en modo "wb" (write binary),
# porque una imagen no es texto.
# Resultado esperado: si el usuario elige 1, imprime:
# Libro: Sharp Objects
# Portada guardada como portada_1.jpg
# En la carpeta: (ruta de la carpeta del programa)
# --------------------------------------------------
nombre = f"portada_{eleccion}.jpg"
ruta = os.path.join(carpeta_actual, nombre)

respuesta_imagen = requests.get(urls_portadas[posicion]).content

foto = open(ruta, "wb")
foto.write(respuesta_imagen)
foto.close()

print(f"\nLibro: {titulos_4_o_5_estrellas[posicion]}")
print(f"Portada guardada como {nombre}")
print(f"En la carpeta: {carpeta_actual}")