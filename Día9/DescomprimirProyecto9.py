# ==================================================
# Descomprimir Proyecto 9
# Objetivo: Descomprimir el archivo Proyecto+Dia+9.zip
# con el módulo shutil para obtener el archivo
# Instrucciones.txt y la carpeta Mi_Gran_Directorio.
# Requerimiento: Usar el código aprendido en el día 9
# (no descomprimir a mano).
# ==================================================

# --------------------------------------------------
# Importación de módulos
# shutil -> descomprime el .zip en una sola línea
# os     -> arma las rutas a partir de la carpeta
#           donde está este archivo
# --------------------------------------------------
import os
import shutil

# --------------------------------------------------
# Rutas
# carpeta_actual: carpeta donde está este script
# (Día9), así funciona aunque se ejecute desde otra
# carpeta.
# archivo_zip: el .zip descargado del curso.
# --------------------------------------------------
carpeta_actual = os.path.dirname(os.path.abspath(__file__))
archivo_zip = os.path.join(carpeta_actual, "Proyecto+Dia+9.zip")

print("====== DESCOMPRIMIR PROYECTO 9 ======")

# --------------------------------------------------
# Descomprimir
# shutil.unpack_archive(archivo_zip, carpeta, "zip")
# extrae todo el contenido en la misma carpeta Día9.
# Resultado esperado:
# - Día9/Instrucciones.txt
# - Día9/Mi_Gran_Directorio/...
# --------------------------------------------------
try:
    shutil.unpack_archive(archivo_zip, carpeta_actual, "zip")
    print(f"Se descomprimió {os.path.basename(archivo_zip)} en {carpeta_actual}")
except FileNotFoundError:
    print(f"No se encontró {archivo_zip}. Revisa que esté en la carpeta.")
