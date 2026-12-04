# ==================================================
# Práctica Módulo Collections 2 (caso real)
# Objetivo: registrar los datos de un cliente con
# defaultdict y consultarlos, mostrando un valor por
# defecto cuando el dato no existe
# ==================================================

# --------------------------------------------------
# Importación de módulos
# defaultdict: diccionario del módulo collections
# que devuelve un valor por defecto cuando se busca
# una clave que no existe, en lugar de dar error
# --------------------------------------------------
from collections import defaultdict

# --------------------------------------------------
# Creación del diccionario
# datos_cliente: defaultdict que devuelve el texto
# "Valor no hallado" cuando se busca un dato que
# no fue registrado (lo define la función lambda)
# --------------------------------------------------
datos_cliente = defaultdict(lambda: "Valor no hallado")

# --------------------------------------------------
# Registro de datos
# Se pide al usuario el nombre, la edad y la ciudad
# del cliente, y cada uno se guarda con su clave
# --------------------------------------------------
datos_cliente["nombre"] = input("Nombre del cliente: ")
datos_cliente["edad"] = int(input("Edad del cliente: "))
datos_cliente["ciudad"] = input("Ciudad del cliente: ")

# --------------------------------------------------
# Datos disponibles
# datos_disponibles: texto con las claves del
# diccionario unidas por comas con join(), para
# indicarle al usuario qué puede consultar
# --------------------------------------------------
datos_disponibles = ", ".join(datos_cliente.keys())
print(f"\nDatos registrados: {datos_disponibles}")

# --------------------------------------------------
# Consulta de datos
# consulta: dato que el usuario quiere ver, sin
# espacios y en minúsculas
# El ciclo while se repite mientras el usuario no
# escriba "salir"; en cada vuelta muestra el dato
# pedido o "Valor no hallado" si no existe, y vuelve
# a preguntar
# Resultado esperado (Ana, 44, Monterrey; consultas:
# edad, teléfono, salir):
# Datos registrados: nombre, edad, ciudad
# edad: 44
# teléfono: Valor no hallado
# Consulta terminada
# --------------------------------------------------
consulta = input("¿Qué dato quieres consultar? (escribe 'salir' para terminar): ").strip().lower()

while consulta != "salir":
    print(f"{consulta}: {datos_cliente[consulta]}")
    consulta = input("¿Qué dato quieres consultar? (escribe 'salir' para terminar): ").strip().lower()

print("Consulta terminada")