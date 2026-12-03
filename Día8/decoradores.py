# ==========================================================================
# PRÁCTICA: Decoradores en Python - Registro de visitantes
# OBJETIVO: Usar un decorador que agregue un mensaje de inicio y de cierre
#           a las funciones que dan formato a los datos del visitante:
#           el nombre en MAYÚSCULAS (para el gafete) y el correo en
#           minúsculas (para guardarlo sin errores).
# ==========================================================================


# --------------------------------------------------------------------------
# DECORADOR: decorar_registro
# Recibe una función y devuelve otra función que imprime un mensaje antes
# y después de ejecutar la función original.
# --------------------------------------------------------------------------
def decorar_registro(funcion):

    # Función interna que envuelve a la función original
    def otra_funcion(dato):
        print("\n--- Procesando dato del visitante ---")
        funcion(dato)
        print("--- Dato registrado correctamente ---")

    # Se devuelve la función interna (sin paréntesis, no se ejecuta aquí)
    return otra_funcion


# --------------------------------------------------------------------------
# FUNCIÓN: mayuscula
# Imprime el nombre en mayúsculas, como aparecerá en el gafete.
# --------------------------------------------------------------------------
def mayuscula(texto):
    print(f"Nombre para el gafete: {texto.upper()}")


# --------------------------------------------------------------------------
# FUNCIÓN: minuscula
# Imprime el correo en minúsculas, como se guardará en el sistema.
# --------------------------------------------------------------------------
def minuscula(texto):
    print(f"Correo registrado: {texto.lower()}")


# --------------------------------------------------------------------------
# FUNCIONES DECORADAS
# Se pasan las funciones al decorador y se guardan en nuevas variables.
# --------------------------------------------------------------------------
mayuscula_decorada = decorar_registro(mayuscula)
minuscula_decorada = decorar_registro(minuscula)


# --------------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# Pide los datos al visitante y los procesa con las funciones decoradas.
# --------------------------------------------------------------------------
print("===== REGISTRO DE VISITANTES =====")

nombre = input("Escribe tu nombre completo: ")
correo = input("Escribe tu correo electrónico: ")

mayuscula_decorada(nombre)
minuscula_decorada(correo)

print("\n¡Bienvenido! Tu registro está completo.")