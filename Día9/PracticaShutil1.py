# ==================================================
# Práctica Shutil 1 - Envío de reporte comprimido
# Objetivo: Comprimir y descomprimir el archivo
# mi_texto_B.txt con el módulo shutil, pidiendo al
# usuario los nombres del .zip y de la carpeta.
# Requerimiento: Comprimir y descomprimir archivos
# en formato .zip sin perder información.
# Caso real: un analista comprime un reporte para
# enviarlo a otra área, y quien lo recibe lo
# descomprime en una carpeta propia.
# ==================================================

# --------------------------------------------------
# Importación del módulo
# Se importa el módulo shutil, que permite crear y
# extraer archivos comprimidos con una sola línea.
# --------------------------------------------------
import shutil

# --------------------------------------------------
# Datos fijos
# archivo_original: nombre del reporte que se va a
# comprimir (debe estar en la misma carpeta desde
# donde se ejecuta el programa).
# --------------------------------------------------
archivo_original = "mi_texto_B.txt"

print("====== ENVÍO DE REPORTE COMPRIMIDO (SHUTIL) ======")

# --------------------------------------------------
# Comprimir el reporte
# archivo_destino: nombre del .zip que escribe el
# usuario (shutil le agrega .zip solo).
# shutil.make_archive(destino, "zip", carpeta_origen,
# archivo) recibe:
# - archivo_destino -> nombre del .zip a crear
# - "zip"           -> formato de compresión
# - "."             -> carpeta origen (la actual)
# - archivo_original -> solo comprime este archivo y
#   no toda la carpeta
# Devuelve la ruta del .zip creado.
# --------------------------------------------------
archivo_destino = input("Escribe el nombre del archivo comprimido (sin .zip): ")

try:
    ruta_zip = shutil.make_archive(archivo_destino, "zip", ".", archivo_original)
    print(f"Reporte comprimido en: {ruta_zip}")

# Si el reporte no existe, se avisa y termina el programa
except FileNotFoundError:
    print(f"No se encontró {archivo_original}. Revisa que esté en la carpeta.")
    exit()

# --------------------------------------------------
# Descomprimir el reporte
# carpeta_extraccion: nombre de la carpeta donde se
# guardará el reporte (si no existe, shutil la crea).
# shutil.unpack_archive(archivo_zip, carpeta, "zip")
# extrae todo el contenido del .zip en esa carpeta.
# Resultado esperado: si el usuario escribe
# reporte_B y después Recibidos, imprime:
# Reporte comprimido en: ...\reporte_B.zip
# mi_texto_B.txt se descomprimió en la carpeta Recibidos
# --------------------------------------------------
carpeta_extraccion = input("Escribe el nombre de la carpeta donde se descomprimirá: ")

shutil.unpack_archive(ruta_zip, carpeta_extraccion, "zip")
print(f"{archivo_original} se descomprimió en la carpeta {carpeta_extraccion}")
