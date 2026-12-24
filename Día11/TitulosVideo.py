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
# Menú para elegir la sección
# opcion: número que escribe el usuario. Empieza vacía para
# que el ciclo pueda iniciar
# seccion: ID de la sección en la página, según la opción
# titulos: lista con las etiquetas h3 de esa sección
# while: repite el menú mientras la opción no sea 3
# if / elif / else: revisa qué opción eligió el usuario
# for: recorre la lista titulos e imprime cada texto
# Resultado esperado: con 1, 3 títulos; con 2, 5 títulos;
# con 3, termina el programa; con otra opción, un aviso
# --------------------------------------------------
opcion = ''

while opcion != '3':
    print()
    print('Secciones disponibles:')
    print('1. Mis Presentaciones')
    print('2. Mis Entrevistas')
    print('3. Salir')
    opcion = input('Escribe el número de la opción que quieres: ')

    # Asignar el ID de la sección, o dejarlo vacío
    if opcion == '1':
        seccion = 'videos'
    elif opcion == '2':
        seccion = 'interviews'
    else:
        seccion = ''

    # Mostrar los títulos, la despedida o el aviso
    if seccion != '':
        titulos = sopa.select('#' + seccion + ' h3')
        print('Títulos encontrados:', len(titulos))
        for titulo in titulos:
            print(titulo.get_text())
    elif opcion == '3':
        print('Hasta luego')
    else:
        print('Esa opción no existe. Escribe 1, 2 o 3')