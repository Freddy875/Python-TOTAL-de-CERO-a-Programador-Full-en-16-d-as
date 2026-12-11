# ==================================================
# Práctica Zipfile 1 - Respaldo de documentos
# Objetivo: Comprimir y descomprimir el archivo
# mi_texto_A.txt con el módulo zipfile, usando un
# menú donde el usuario elige qué hacer.
# Requerimiento: Comprimir y descomprimir archivos
# en formato .zip sin perder información.
# Caso real: un empleado respalda un documento en
# un archivo .zip para ahorrar espacio o enviarlo
# por correo, y después lo recupera.
# ==================================================

# --------------------------------------------------
# Importación del módulo
# Se importa el módulo zipfile, que permite crear,
# leer y extraer archivos .zip.
# --------------------------------------------------
import zipfile

# --------------------------------------------------
# Datos fijos
# archivo_original: nombre del documento que se va
# a respaldar (debe estar en la misma carpeta desde
# donde se ejecuta el programa).
# --------------------------------------------------
archivo_original = "mi_texto_A.txt"

# --------------------------------------------------
# Función comprimir
# Pide al usuario el nombre del respaldo, crea el
# archivo .zip en modo escritura ("w") y guarda en
# él el documento original con write().
# with cierra el .zip automáticamente al terminar,
# igual que hacer mi_zip.close().
# --------------------------------------------------
def comprimir():
    """
    Comprime archivo_original en un archivo .zip.

    Parámetros:
        No recibe parámetros; el nombre del .zip se
        pide al usuario con input.

    Devuelve:
        No devuelve nada; imprime si el respaldo se
        creó o si no se encontró el documento.
    """
    nombre_zip = input("Escribe el nombre del respaldo (sin .zip): ") + ".zip"

    try:
        with zipfile.ZipFile(nombre_zip, "w") as mi_zip:
            # Guardar el documento dentro del .zip
            mi_zip.write(archivo_original)
        print(f"Respaldo creado: {archivo_original} se guardó en {nombre_zip}")

    # Si el documento no existe, se avisa al usuario
    except FileNotFoundError:
        print(f"No se encontró {archivo_original}. Revisa que esté en la carpeta.")


# --------------------------------------------------
# Función descomprimir
# Pide el nombre del respaldo, lo abre en modo
# lectura ("r") y pregunta si se extraen todos los
# archivos con extractall() o solo el documento con
# extract(). Los archivos se extraen en la carpeta
# "Recuperados" para no reemplazar el original.
# --------------------------------------------------
def descomprimir():
    """
    Descomprime un archivo .zip en la carpeta Recuperados.

    Parámetros:
        No recibe parámetros; el nombre del .zip y la
        opción de extracción se piden con input.

    Devuelve:
        No devuelve nada; imprime el resultado de la
        extracción o un aviso si no existe el .zip.
    """
    nombre_zip = input("Escribe el nombre del respaldo a recuperar (sin .zip): ") + ".zip"

    try:
        with zipfile.ZipFile(nombre_zip, "r") as mi_zip:
            opcion = input("¿Extraer todo (T) o solo el documento (D)?: ").upper()

            # Extraer todos los archivos del .zip
            if opcion == "T":
                mi_zip.extractall("Recuperados")
                print(f"Se extrajeron todos los archivos de {nombre_zip} en la carpeta Recuperados")
            # Extraer solo el documento original
            else:
                mi_zip.extract(archivo_original, "Recuperados")
                print(f"Se extrajo {archivo_original} en la carpeta Recuperados")

    # Si el respaldo no existe, se avisa al usuario
    except FileNotFoundError:
        print(f"No existe el respaldo {nombre_zip}.")


# --------------------------------------------------
# Menú principal
# El ciclo while muestra el menú hasta que el
# usuario elige 3 (Salir) y se sale con break.
# match case compara la elección con cada opción
# del menú; case _ atrapa cualquier otra respuesta.
# Resultado esperado: si el usuario elige 1, escribe
# respaldo_A, luego elige 2, escribe respaldo_A y T,
# imprime:
# Respaldo creado: mi_texto_A.txt se guardó en respaldo_A.zip
# Se extrajeron todos los archivos de respaldo_A.zip en la carpeta Recuperados
# --------------------------------------------------
print("====== RESPALDO DE DOCUMENTOS (ZIPFILE) ======")

while True:
    print("\n1. Comprimir documento")
    print("2. Descomprimir respaldo")
    print("3. Salir")
    eleccion = input("Elige una opción: ")

    match eleccion:
        case "1":
            comprimir()
        case "2":
            descomprimir()
        case "3":
            print("¡Hasta luego!")
            break
        case _:
            print("Opción no válida, intenta de nuevo")
