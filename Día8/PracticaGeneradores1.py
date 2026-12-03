# ==================================================
# Práctica Generadores 1
# Objetivo: Crear un generador que devuelva una
# secuencia infinita de números consecutivos,
# iniciando desde el 1, cada vez que se llame
# con next()
# ==================================================


# --------------------------------------------------
# Función generadora infinita
# n: número actual de la secuencia, inicia en 1.
# El ciclo while True nunca termina: en cada vuelta,
# yield entrega el valor de n, pausa la función y,
# al volver a llamarla con next(), continúa desde
# ahí sumando 1 a n
# --------------------------------------------------
def generador_infinito():
    """
    Genera números consecutivos de forma infinita.

    Parámetros:
        Ninguno

    Devuelve:
        int: el siguiente número de la secuencia
        (1, 2, 3, ...) cada vez que se llama next()
    """
    n = 1
    while True:
        yield n
        n += 1


# --------------------------------------------------
# Crear el generador
# generador: objeto generador; todavía no produce
# ningún número hasta que se le pide con next()
# --------------------------------------------------
generador = generador_infinito()


# --------------------------------------------------
# Mostrar una salida restringida
# cantidad: cuántos números quiere ver el usuario.
# Como el generador es infinito, el ciclo for con
# range() limita cuántas veces se llama next(); en
# cada vuelta se imprime el siguiente número
# Resultado esperado (si cantidad = 5):
# 1
# 2
# 3
# 4
# 5
# --------------------------------------------------
cantidad = int(input("¿Cuántos números quieres ver? "))

for repeticion in range(cantidad):
    print(next(generador))