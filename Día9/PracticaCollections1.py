# ==================================================
# Práctica Módulo Collections 1 (caso real)
# Objetivo: registrar los votos de cada comida con
# Counter y mostrarlas de mayor a menor
# ==================================================

# --------------------------------------------------
# Importación de módulos
# Counter: clase del módulo collections que guarda
# cuántas veces aparece cada elemento y permite
# ordenarlos de mayor a menor
# --------------------------------------------------
from collections import Counter

# --------------------------------------------------
# Captura de votos
# comidas: lista de opciones de la votación
# contador: objeto Counter vacío donde cada comida
# será una clave y sus votos el valor
# El ciclo for recorre cada comida de la lista y
# pide al usuario cuántos votos recibió
# --------------------------------------------------
comidas = ["pizza", "tacos", "sushi"]
contador = Counter()

for comida in comidas:
    contador[comida] = int(input(f"¿Cuántos votaron por {comida}? "))

# --------------------------------------------------
# Total de votos
# total_votos: suma de los votos de todas las
# comidas, usando values() del contador
# --------------------------------------------------
total_votos = sum(contador.values())

# --------------------------------------------------
# Resultados de la votación
# El ciclo for recorre contador.most_common(), que
# devuelve pares (comida, cantidad) ordenados de
# más a menos votos
# ganadora: primer par de most_common(1), la comida
# con más votos
# Resultado esperado (pizza 2, tacos 3, sushi 1):
# Total de votos: 6
# tacos: 3 votos
# pizza: 2 votos
# sushi: 1 votos
# La comida ganadora es tacos con 3 votos
# --------------------------------------------------
print(f"\nTotal de votos: {total_votos}")
print("Resultados de mayor a menor:")
for comida, cantidad in contador.most_common():
    print(f"{comida}: {cantidad} votos")

ganadora = contador.most_common(1)[0]
print(f"\nLa comida ganadora es {ganadora[0]} con {ganadora[1]} votos")