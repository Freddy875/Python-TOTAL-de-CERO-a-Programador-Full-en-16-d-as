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
# Mostrar las secciones disponibles
# opcion: número que escribe el usuario
# seccion: ID de la sección en la página, según la opción
# if / elif / else: asigna el ID que corresponde, o lo deja
# vacío si la opción no existe
# Resultado esperado: el menú con las 2 opciones
# --------------------------------------------------
print()
print('Secciones disponibles:')
print('1. Mis Presentaciones')
print('2. Mis Entrevistas')
opcion = input('Escribe el número de la sección que quieres ver: ')

if opcion == '1':
    seccion = 'videos'
elif opcion == '2':
    seccion = 'interviews'
else:
    seccion = ''

# --------------------------------------------------
# Extraer los títulos de la sección elegida
# titulos: lista con las etiquetas h3 de esa sección
# if: revisa si la opción no era válida
# for: recorre la lista titulos e imprime cada texto
# Resultado esperado: con 1, 3 títulos; con 2, 5 títulos;
# con otra opción, un aviso
# --------------------------------------------------
if seccion == '':
    print('Esa opción no existe. Escribe 1 o 2')
else:
    titulos = sopa.select('#' + seccion + ' h3')
    print('Títulos encontrados:', len(titulos))
    for titulo in titulos:
        print(titulo.get_text())