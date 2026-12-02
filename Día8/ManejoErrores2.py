# ==================================================
# Práctica Manejo de Errores 2 (versión VS Code)
# Objetivo: implementar un manejador de errores
# dentro de la función cociente() para controlar
# los errores TypeError y ZeroDivisionError, y
# probarla con valores que ingresa el usuario.
# ==================================================


# --------------------------------------------------
# Función cociente
# Divide num1 entre num2 dentro de un bloque try.
# - try: intenta hacer la división y la guarda en
#   la variable resultado.
# - except TypeError: se ejecuta si alguno de los
#   argumentos no es un número.
# - except ZeroDivisionError: se ejecuta si num2
#   es cero.
# - else: se ejecuta solo si no hubo error e
#   imprime el resultado.
# --------------------------------------------------
def cociente(num1, num2):
    """
    Imprime el cociente de dos números y maneja los errores de tipo
    y de división por cero.

    Parámetros:
        num1: número que se va a dividir (dividendo).
        num2: número entre el que se divide (divisor).

    Devuelve:
        None. Solo imprime el resultado o el mensaje de error.
    """
    try:
        resultado = num1 / num2
    except TypeError:
        print("Los argumentos a ingresar deben ser números")
    except ZeroDivisionError:
        print("El segundo argumento no debe ser cero")
    else:
        print(resultado)


# --------------------------------------------------
# Función convertir
# input() siempre devuelve texto, así que esta
# función intenta convertirlo a número.
# - try: convierte el texto a float.
# - except ValueError: si el texto no es un número
#   (por ejemplo "abc"), lo devuelve sin cambios
#   para que cociente() genere el TypeError.
# --------------------------------------------------
def convertir(valor):
    """
    Convierte un texto a número si es posible.

    Parámetros:
        valor: texto ingresado por el usuario.

    Devuelve:
        float si el texto es un número; el texto original si no lo es.
    """
    try:
        return float(valor)
    except ValueError:
        return valor


# --------------------------------------------------
# Programa principal
# Solo se ejecuta al correr este archivo
# directamente.
# Variables:
# - dato1: primer valor que escribe el usuario.
# - dato2: segundo valor que escribe el usuario.
# Resultado esperado:
#   10 y 2   -> 5.0
#   10 y abc -> Los argumentos a ingresar deben ser números
#   10 y 0   -> El segundo argumento no debe ser cero
# --------------------------------------------------
if __name__ == "__main__":
    dato1 = input("Ingresa el primer número: ")
    dato2 = input("Ingresa el segundo número: ")

    cociente(convertir(dato1), convertir(dato2))