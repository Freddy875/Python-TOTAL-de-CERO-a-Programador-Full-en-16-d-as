# ==========================================================
# Práctica Manejo de Errores 3
# Objetivo: Implementar un manejador de errores dentro de la
# función abrir_archivo(). Si el archivo no existe u ocurre
# otro error, se imprime un mensaje; si no, se indica que se
# abrió con éxito. En todos los casos se finaliza la ejecución.
# ==========================================================


# ----------------------------------------------------------
# Función abrir_archivo
# Recibe el nombre de un archivo e intenta abrirlo.
# Maneja los errores con try / except / else / finally.
# ----------------------------------------------------------
def abrir_archivo(nombre_archivo):
    # try: aquí va lo que la función haría habitualmente
    try:
        archivo = open(nombre_archivo)
    # except FileNotFoundError: se ejecuta si el archivo no existe
    except FileNotFoundError:
        print("El archivo no fue encontrado")
    # except: se ejecuta si ocurre cualquier otro error
    except:
        print("Error desconocido")
    # else: se ejecuta solo si no hubo ningún error en el try
    else:
        print("Abriendo exitosamente")
    # finally: se ejecuta siempre, haya error o no
    finally:
        print("Finalizando ejecución")


# ----------------------------------------------------------
# Pedir el nombre del archivo al usuario
# Se solicita el nombre del archivo y se envía a la función
# abrir_archivo()
# Resultado esperado:
#   archivo que existe    -> Abriendo exitosamente
#                            Finalizando ejecución
#   archivo que no existe -> El archivo no fue encontrado
#                            Finalizando ejecución
#   .  (una carpeta)      -> Error desconocido
#                            Finalizando ejecución
# ----------------------------------------------------------
nombre = input("Escribe el nombre del archivo: ")
abrir_archivo(nombre)