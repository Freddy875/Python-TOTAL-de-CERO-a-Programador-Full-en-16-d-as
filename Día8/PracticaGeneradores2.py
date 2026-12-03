# ==================================================
# Práctica Generadores 2
# Objetivo: Crear un generador que devuelva una
# secuencia infinita de múltiplos de 7, iniciando
# desde el 7, cada vez que se llame con next()
# ==================================================


# --------------------------------------------------
# Función generadora de múltiplos de 7
# n: múltiplo actual de la secuencia, inicia en 7.
# El ciclo while True nunca termina: en cada vuelta,
# yield entrega el valor de n, pausa la función y,
# al volver a llamarla con next(), continúa desde
# ahí sumando 7 a n
# --------------------------------------------------
def generador_multiplos_de_7():
    """
    Genera múltiplos de 7 de forma infinita.

    Parámetros:
        Ninguno

    Devuelve:
        int: el siguiente múltiplo de 7 de la
        secuencia (7, 14, 21, ...) cada vez que se
        llama next()
    """
    n = 7
    while True:
        yield n
        n += 7


# --------------------------------------------------
# Crear el generador
# generador: objeto generador; todavía no produce
# ningún múltiplo hasta que se le pide con next()
# --------------------------------------------------
generador = generador_multiplos_de_7()


# --------------------------------------------------
# Mostrar una salida restringida
# cantidad: cuántos múltiplos quiere ver el usuario.
# Como el generador es infinito, el ciclo for con
# range() limita cuántas veces se llama next(); en
# cada vuelta se imprime el siguiente múltiplo
# Resultado esperado (si cantidad = 5):
# 7
# 14
# 21
# 28
# 35
# --------------------------------------------------
cantidad = int(input("¿Cuántos múltiplos de 7 quieres ver? "))

for repeticion in range(cantidad):
    print(next(generador))