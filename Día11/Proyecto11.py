# ==================================================
# Proyecto del Día 11 - Buscador de libros mejor
# calificados
# Objetivo: Obtener los títulos de todos los libros
# de Books to Scrape que tienen 4 o 5 estrellas.
# Requerimiento: Recorrer las 50 páginas del catálogo
# (paginación) y guardar solo los títulos que cumplen
# la condición de las estrellas (filtrado condicional)
# en una sola lista.
# Caso real: una persona quiere comprar un libro bien
# calificado y lo busca por una palabra del título.
# ==================================================

# --------------------------------------------------
# Importación de las bibliotecas
# BeautifulSoup: convierte el HTML en una sopa donde
# se pueden buscar etiquetas.
# requests: hace la petición al sitio web.
# --------------------------------------------------
from bs4 import BeautifulSoup
import requests

# --------------------------------------------------
# Lista de resultados
# titulos_4_o_5_estrellas: guarda los títulos de todo
# el sitio. Se crea una sola vez, antes del ciclo; si
# estuviera adentro, se vaciaría en cada página.
# --------------------------------------------------
titulos_4_o_5_estrellas = []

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
# if: si la lista tiene "Four" o "Five", el título se
# agrega a la lista. Si no, el libro se descarta.
# titulo: atributo title del enlace que está en el h3.
# Ahí viene completo; el texto visible está recortado.
# Resultado esperado:
# Página 1 de 50 revisada. Libros encontrados: 8
# ...
# Página 50 de 50 revisada. Libros encontrados: 375
# --------------------------------------------------
print("Buscando libros de 4 o 5 estrellas. Puede tardar un poco...\n")

for pagina in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/page-{pagina}.html"
    respuesta = requests.get(url)
    sopa = BeautifulSoup(respuesta.content, "lxml")

    libros = sopa.find_all("article", class_="product_pod")

    for libro in libros:
        rating = libro.find("p", class_="star-rating")
        clases_rating = rating["class"]

        if "Four" in clases_rating or "Five" in clases_rating:
            titulo = libro.find("h3").find("a")["title"]
            titulos_4_o_5_estrellas.append(titulo)

    print(f"Página {pagina} de 50 revisada. Libros encontrados: {len(titulos_4_o_5_estrellas)}")

# --------------------------------------------------
# Mostrar la lista completa
# Se imprime una sola vez, cuando ya terminaron las 50
# páginas. El ciclo for muestra un título por renglón.
# enumerate() da el índice, y se le suma 1 para empezar
# a contar desde 1.
# Resultado esperado: 375 títulos. Los primeros son:
# 1. Sharp Objects
# 2. Sapiens: A Brief History of Humankind
# 3. The Dirty Little Secrets of Getting Your Dream Job
# --------------------------------------------------
print("\n====== LIBROS CON 4 O 5 ESTRELLAS ======")

for indice, titulo in enumerate(titulos_4_o_5_estrellas):
    print(f"{indice + 1}. {titulo}")

# --------------------------------------------------
# Buscar un libro por palabra
# palabra: texto que escribe el usuario. Los títulos
# están en inglés.
# Ciclo while: repite la búsqueda hasta que el usuario
# presione Enter sin escribir nada.
# encontrados: cuenta los títulos que coinciden. Vuelve
# a 0 en cada búsqueda.
# lower(): pasa la palabra y el título a minúsculas,
# para que "History" y "history" den el mismo resultado.
# Resultado esperado: si el usuario escribe history,
# muestra 6 títulos. Los dos primeros son:
# - Sapiens: A Brief History of Humankind
# - Greek Mythic History
# --------------------------------------------------
print("\n====== BUSCADOR DE LIBROS ======")
palabra = input("Escribe una palabra del título en inglés (o Enter para salir): ")

while palabra != "":
    encontrados = 0

    for titulo in titulos_4_o_5_estrellas:
        if palabra.lower() in titulo.lower():
            print(f"- {titulo}")
            encontrados += 1

    print(f"Libros encontrados: {encontrados}")
    palabra = input("\nEscribe otra palabra (o Enter para salir): ")

print("Hasta luego")