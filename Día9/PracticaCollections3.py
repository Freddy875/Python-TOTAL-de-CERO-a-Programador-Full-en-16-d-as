# ==================================================
# Práctica Módulo Collections 3 (caso real)
# Objetivo: administrar el itinerario de un viaje
# con deque, agregando y quitando ciudades por ambos
# extremos
# ==================================================

# --------------------------------------------------
# Importación de módulos
# deque: cola doblemente terminada del módulo
# collections que permite agregar y quitar
# elementos por la izquierda y por la derecha
# --------------------------------------------------
from collections import deque

# --------------------------------------------------
# Itinerario inicial
# lista_ciudades: deque con las ciudades del viaje
# en el orden en que se visitarán
# --------------------------------------------------
lista_ciudades = deque(["Londres", "Berlin", "París", "Madrid", "Roma", "Moscú"])

# --------------------------------------------------
# Menú del itinerario
# El ciclo while se repite hasta que el usuario
# elija la opción 5 (salir). En cada vuelta muestra
# el itinerario actual, unido con " → " por join(),
# y las opciones disponibles
# opción: número de la acción que elige el usuario
# - 1: appendleft() agrega una ciudad al inicio
# - 2: append() agrega una ciudad al final
# - 3: popleft() quita la primera ciudad
# - 4: pop() quita la última ciudad
# Antes de quitar se revisa con len() que el
# itinerario no esté vacío
# Resultado esperado (opción 1 con Lisboa y luego
# opción 4):
# Lisboa se agregó al inicio
# Itinerario: Lisboa → Londres → Berlin → París →
# Madrid → Roma → Moscú
# Moscú se quitó del final
# Itinerario: Lisboa → Londres → Berlin → París →
# Madrid → Roma
# --------------------------------------------------
opción = ""

while opción != "5":
    print(f"\nItinerario: {' → '.join(lista_ciudades)}")
    print("1. Agregar ciudad al inicio")
    print("2. Agregar ciudad al final")
    print("3. Quitar la primera ciudad")
    print("4. Quitar la última ciudad")
    print("5. Salir")
    opción = input("Elige una opción (1-5): ").strip()

    if opción == "1":
        ciudad = input("¿Qué ciudad quieres agregar al inicio? ").strip()
        lista_ciudades.appendleft(ciudad)
        print(f"{ciudad} se agregó al inicio")
    elif opción == "2":
        ciudad = input("¿Qué ciudad quieres agregar al final? ").strip()
        lista_ciudades.append(ciudad)
        print(f"{ciudad} se agregó al final")
    elif opción == "3":
        if len(lista_ciudades) > 0:
            ciudad = lista_ciudades.popleft()
            print(f"{ciudad} se quitó del inicio")
        else:
            print("El itinerario está vacío")
    elif opción == "4":
        if len(lista_ciudades) > 0:
            ciudad = lista_ciudades.pop()
            print(f"{ciudad} se quitó del final")
        else:
            print("El itinerario está vacío")
    elif opción != "5":
        print("Opción no válida, elige un número del 1 al 5")

print(f"\nItinerario final: {' → '.join(lista_ciudades)}")