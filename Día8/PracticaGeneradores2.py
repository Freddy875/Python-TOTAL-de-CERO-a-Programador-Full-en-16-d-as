def generador_multiplos_de_7():
    n = 7
    while True:
        yield n
        n += 7

generador = generador_multiplos_de_7()