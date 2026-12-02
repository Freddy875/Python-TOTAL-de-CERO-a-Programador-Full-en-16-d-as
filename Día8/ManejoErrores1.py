# ==========================================================
# Práctica Manejo de Errores 1
# Objetivo: implementar un manejador de errores simple dentro
# de la función suma(). Si ocurre cualquier error, se imprime
# "Error inesperado"; si no, se muestra el resultado de la suma.
# ==========================================================


# ----------------------------------------------------------
# Función suma
# Recibe dos valores, intenta convertirlos a número y sumarlos.
# Maneja los errores con try / except / else.
# ----------------------------------------------------------
def suma(num1, num2):
    # try: aquí va lo que la función haría habitualmente.
    # input() devuelve texto, por eso se convierte con float();
    # si el usuario escribe algo que no es número, se genera un error
    try:
        resultado = float(num1) + float(num2)
    # except: se ejecuta si ocurre cualquier error dentro del try
    except:
        print("Error inesperado")
    # else: se ejecuta solo si no hubo ningún error en el try
    else:
        print(resultado)


# ----------------------------------------------------------
# Pedir los valores al usuario
# Se solicitan los dos números y se envían a la función suma()
# ----------------------------------------------------------
valor1 = input("Escribe el primer número: ")
valor2 = input("Escribe el segundo número: ")
suma(valor1, valor2)