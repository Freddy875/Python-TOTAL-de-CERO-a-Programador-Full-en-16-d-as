# ==================================================
# Práctica: Extraer etiquetas con requests y BeautifulSoup
# Objetivo: Obtener el código HTML de una página web y
# extraer el título, los encabezados y la etiqueta que
# elija el usuario
# ==================================================

# --------------------------------------------------
# Importar las bibliotecas
# BeautifulSoup: convierte el HTML en un objeto navegable
# requests: hace la solicitud a la página web
# sys: permite configurar la salida de Python
# Instalación: pip install beautifulsoup4 lxml requests
# --------------------------------------------------
from bs4 import BeautifulSoup
import requests
import sys

# --------------------------------------------------
# Mostrar bien los acentos
# reconfigure: hace que print use UTF-8, la codificación
# que incluye los acentos, la ñ y los signos ¿ ¡
# --------------------------------------------------
sys.stdout.reconfigure(encoding='utf-8')

# --------------------------------------------------
# Obtener la página web
# resultado: guarda la respuesta del sitio. El método get
# significa obtener y recibe la URL de la página
# Resultado esperado: <Response [200]>, que significa que
# la búsqueda fue exitosa
# --------------------------------------------------
resultado = requests.get('https://fede-garay.vercel.app/')
print(resultado)

# --------------------------------------------------
# Convertir el texto en una sopa
# resultado.text: el código HTML de la página como string
# sopa: el mismo código, pero en un objeto BeautifulSoup
# que permite buscar etiquetas
# 'lxml': motor que transforma el string en ese objeto
# Resultado esperado: el tipo str y el tipo BeautifulSoup
# --------------------------------------------------
sopa = BeautifulSoup(resultado.text, 'lxml')
print(type(resultado.text))
print(type(sopa))

# --------------------------------------------------
# Extraer el título de la página
# select: busca una etiqueta y siempre devuelve una lista,
# aunque solo encuentre un elemento
# Resultado esperado: una lista con la etiqueta title
# --------------------------------------------------
print(sopa.select('title'))

# --------------------------------------------------
# Extraer los encabezados h2
# encabezados: lista con todas las etiquetas h2
# len: cuenta cuántos elementos tiene la lista
# [0]: accede al primer elemento de la lista
# get_text: extrae solo el texto, sin etiquetas ni clases
# Resultado esperado: 4 y Mis Presentaciones
# --------------------------------------------------
encabezados = sopa.select('h2')
print(len(encabezados))
print(encabezados[0].get_text())

# --------------------------------------------------
# Buscar la etiqueta que elija el usuario
# opciones: lista con las etiquetas que se pueden buscar
# input: pregunta en la terminal y guarda la respuesta
# strip y lower: quitan espacios y pasan a minúsculas, así
# H1 y h1 funcionan igual
# while: repite la pregunta si la respuesta no es válida
# elementos: lista con todas las etiquetas encontradas
# for: recorre la lista elementos y en cada vuelta imprime
# el texto de un elemento
# Resultado esperado: la cantidad de etiquetas encontradas
# y el texto de cada una
# --------------------------------------------------
opciones = ['h1', 'h2', 'h3', 'p', 'a', 'span']

print('Etiquetas disponibles:', ', '.join(opciones))
etiqueta = input('¿Qué etiqueta quieres ver? ').strip().lower()

while etiqueta not in opciones:
    print('Esa etiqueta no está en la lista')
    etiqueta = input('¿Qué etiqueta quieres ver? ').strip().lower()

elementos = sopa.select(etiqueta)
print('Etiquetas', etiqueta, 'encontradas:', len(elementos))

for elemento in elementos:
    print(elemento.get_text())
