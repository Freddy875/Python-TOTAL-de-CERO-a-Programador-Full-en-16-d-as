# ==================================================
# Práctica Módulo Collections 1 (caso real)
# Objetivo: contar los votos de una encuesta de
# comida con Counter y mostrar los resultados
# ==================================================

# --------------------------------------------------
# Importación de módulos
# Counter: clase del módulo collections que cuenta
# cuántas veces aparece cada elemento de un iterable
# --------------------------------------------------
from collections import Counter

# --------------------------------------------------
# Captura de votos
# texto_votos: votos que escribe el usuario,
# separados por comas
# votos: lista con cada voto sin espacios y en
# minúsculas, para que "Tacos" y "tacos" cuenten
# igual. Se recorre cada voto del texto separado
# con split(",")
# --------------------------------------------------
texto_votos = input("Escribe los votos separados por comas (ej. tacos, pizza, sushi): ")
votos = [voto.strip().lower() for voto in texto_votos.split(",")]

# --------------------------------------------------
# Conteo de votos
# contador: objeto Counter con cada comida como
# clave y su número de votos como valor
# total_votos: cantidad total de votos recibidos
# --------------------------------------------------
contador = Counter(votos)
total_votos = len(votos)

# --------------------------------------------------
# Resultados de la votación
# El ciclo for recorre contador.most_common(), que
# devuelve pares (comida, cantidad) ordenados de
# más a menos votos, y calcula el porcentaje de
# cada comida sobre el total
# ganadora: primer par de most_common(1), la comida
# con más votos
# Resultado esperado (con: tacos, pizza, tacos,
# sushi, tacos, pizza):
# Total de votos: 6
# tacos: 3 votos (50.0%)
# pizza: 2 votos (33.3%)
# sushi: 1 votos (16.7%)
# La comida ganadora es tacos con 3 votos
# --------------------------------------------------
print(f"\nTotal de votos: {total_votos}")
print("Resultados:")
for comida, cantidad in contador.most_common():
    porcentaje = round(cantidad / total_votos * 100, 1)
    print(f"{comida}: {cantidad} votos ({porcentaje}%)")

ganadora = contador.most_common(1)[0]
print(f"\nLa comida ganadora es {ganadora[0]} con {ganadora[1]} votos")