# ==========================================================
# Práctica Manejo de Errores 2
# Objetivo: Implementar un manejador de errores dentro de la
# función cociente(). Si hay un error de tipo o una división
# por cero, se imprime un mensaje; si no, se muestra el
# resultado de la división.
# ==========================================================


# ----------------------------------------------------------
# Función cociente
# Recibe dos números y los divide.
# Maneja los errores con try / except / else.
# ----------------------------------------------------------
def cociente(num1, num2):
    # try: aquí va lo que la función haría habitualmente
    try:
        resultado = num1 / num2
    # except TypeError: se ejecuta si algún argumento no es un número
    except TypeError:
        print("Los argumentos a ingresar deben ser números")
    # except ZeroDivisionError: se ejecuta si el segundo número es cero
    except ZeroDivisionError:
        print("El segundo argumento no debe ser cero")
    # else: se ejecuta solo si no hubo ningún error en el try
    else:
        print(resultado)


# ----------------------------------------------------------
# Pedir los valores al usuario
# Se solicitan los dos números y se convierten con float()
# porque input() devuelve texto. Si son números, se envían a
# cociente(), que valida que el denominador no sea cero.
# Resultado esperado:
#   10 y 2 -> 5.0
#   10 y 0 -> El segundo argumento no debe ser cero
#   10 y a -> Los argumentos a ingresar deben ser números
# ----------------------------------------------------------
# try: intenta convertir a número los dos datos del usuario
try:
    dato1 = float(input("Ingresa el primer número: "))
    dato2 = float(input("Ingresa el segundo número: "))
# except ValueError: se ejecuta si el usuario escribe algo que no es número
except ValueError:
    print("Los argumentos a ingresar deben ser números")
# else: se ejecuta solo si los dos datos son números
else:
    cociente(dato1, dato2)