def generador_infinito():
    n = 1
    while True:
        yield n
        n += 1

generador = generador_infinito()
