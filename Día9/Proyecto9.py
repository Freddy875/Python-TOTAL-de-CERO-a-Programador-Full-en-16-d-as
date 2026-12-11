# ==================================================
# Proyecto 9 - Buscador de Números de Serie
# Objetivo: Recorrer todas las carpetas y archivos de
# Mi_Gran_Directorio y encontrar los números de serie
# con el formato:
#   [N] + [tres caracteres de texto] + [-] + [5 números]
#   Ejemplo: Nryu-12365
# Solo puede haber un número de serie por archivo.
# Requerimiento: Mostrar los hallazgos en una tabla con
# la fecha de búsqueda (dd/mm/aa), la cantidad de
# números encontrados y la duración de la búsqueda
# redondeada hacia arriba.
# Antes de ejecutarlo hay que correr
# DescomprimirProyecto9.py para tener la carpeta.
# ==================================================

# --------------------------------------------------
# Importación de módulos
# os       -> recorrer el árbol de carpetas con walk()
# re       -> buscar el patrón del número de serie
# time     -> medir cuánto tarda la búsqueda
# math     -> redondear la duración hacia arriba (ceil)
# datetime -> obtener la fecha de hoy
# --------------------------------------------------
import os
import re
import time
import math
import datetime

# --------------------------------------------------
# Datos fijos
# carpeta_raiz: Mi_Gran_Directorio, ubicada junto a
# este script (Día9).
# patron: N + 3 letras + guion + 5 dígitos.
# --------------------------------------------------
carpeta_actual = os.path.dirname(os.path.abspath(__file__))
carpeta_raiz = os.path.join(carpeta_actual, "Mi_Gran_Directorio")
patron = r"N[a-zA-Z]{3}-\d{5}"


# --------------------------------------------------
# Función buscar_numero
# Abre un archivo y busca el patrón en su texto.
# Devuelve el número de serie encontrado o None si
# el archivo no tiene ninguno.
# --------------------------------------------------
def buscar_numero(ruta_archivo):
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        texto = archivo.read()
    resultado = re.search(patron, texto)
    if resultado:
        return resultado.group()
    return None


# --------------------------------------------------
# Función buscar_en_directorio
# Recorre con os.walk() todas las subcarpetas y
# archivos .txt de la carpeta raíz. Guarda en una
# lista cada par (nombre_archivo, numero_serie).
# --------------------------------------------------
def buscar_en_directorio(carpeta):
    hallazgos = []
    for ruta, subcarpetas, archivos in os.walk(carpeta):
        for nombre in archivos:
            if nombre.endswith(".txt"):
                numero = buscar_numero(os.path.join(ruta, nombre))
                if numero:
                    hallazgos.append((nombre, numero))
    return hallazgos


# --------------------------------------------------
# Función mostrar_resultados
# Imprime la tabla con el formato pedido usando \t
# para tabular las columnas.
# --------------------------------------------------
def mostrar_resultados(hallazgos, fecha, duracion):
    print("-" * 52)
    print(f"Fecha de búsqueda: {fecha}")
    print()
    print("ARCHIVO\t\tNRO. SERIE")
    print("-------\t\t----------")
    for nombre, numero in hallazgos:
        print(f"{nombre}\t{numero}")
    print()
    print(f"Números encontrados: {len(hallazgos)}")
    print(f"Duración de la búsqueda: {duracion} segundos")
    print("-" * 52)


# --------------------------------------------------
# Programa principal
# 1. Revisa que exista la carpeta descomprimida.
# 2. Toma el tiempo de inicio, busca y toma el final.
# 3. Redondea la duración hacia arriba con math.ceil.
# 4. Da formato dd/mm/aa a la fecha de hoy.
# 5. Muestra la tabla de resultados.
# --------------------------------------------------
if not os.path.isdir(carpeta_raiz):
    print("No se encontró Mi_Gran_Directorio. Ejecuta primero DescomprimirProyecto9.py")
    exit()

inicio = time.time()
hallazgos = buscar_en_directorio(carpeta_raiz)
fin = time.time()

duracion = math.ceil(fin - inicio)
fecha_hoy = datetime.date.today().strftime("%d/%m/%y")

mostrar_resultados(hallazgos, fecha_hoy, duracion)
