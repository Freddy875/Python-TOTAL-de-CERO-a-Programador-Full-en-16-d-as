# ==================================================
# Práctica: Extraer los títulos de los videos con IDs y loops
# Objetivo: Obtener solo los títulos de los videos de una
# sección de la página, usando su ID y un ciclo for
# ==================================================

# --------------------------------------------------
# Importar las bibliotecas
# BeautifulSoup: convierte el HTML en un objeto navegable
# requests: hace la solicitud a la página web
# --------------------------------------------------
from bs4 import BeautifulSoup
import requests

# --------------------------------------------------
# Obtener la página web
# resultado: guarda la respuesta del sitio
# sopa: el HTML convertido en un objeto BeautifulSoup
# que permite buscar etiquetas
# --------------------------------------------------
resultado = requests.get('https://fede-garay.vercel.app/')
sopa = BeautifulSoup(resultado.text, 'lxml')

# --------------------------------------------------
# Extraer los títulos de las presentaciones
# '#videos h3': el # busca por ID y el espacio indica que
# h3 está adentro de esa sección, sin importar el nivel
# for: recorre la lista de títulos y en cada vuelta
# imprime el texto de uno, sin etiquetas
# Resultado esperado: 3 títulos
# Las Vegas. SSKO 2025
# Lisboa. Udemy Instructor Summit. 2024
# Londres. Udemy PowerUp. McLaren Tech Center
# --------------------------------------------------
print('Títulos de las presentaciones:')
for titulo in sopa.select('#videos h3'):
    print(titulo.get_text())

# --------------------------------------------------
# Extraer los títulos de la sección que elija el usuario
# seccion: ID de la sección que escribe el usuario
# titulos: lista con las etiquetas h3 de esa sección
# if: revisa si la lista está vacía
# for: recorre la lista titulos e imprime cada texto
# Resultado esperado: con videos, 3 títulos; con
# interviews, 5 títulos; con otro ID, un aviso
# --------------------------------------------------
seccion = input('¿De qué sección quieres los videos? (videos, interviews): ')
titulos = sopa.select('#' + seccion + ' h3')

if len(titulos) == 0:
    print('No se encontraron títulos en la sección', seccion)
else:
    print('Títulos encontrados:', len(titulos))
    for titulo in titulos:
        print(titulo.get_text())