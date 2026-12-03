def generador_vidas():
    vidas = 3
    while vidas > 0:
        yield f"Te quedan {vidas} vidas" if vidas > 1 else "Te queda 1 vida"
        vidas -= 1
    yield "Game Over"

perder_vida = generador_vidas()
