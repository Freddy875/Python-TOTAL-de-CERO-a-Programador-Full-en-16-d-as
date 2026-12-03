# ==================================================
# Práctica: Juego de adivinar el número con vidas
# Objetivo: Usar el generador de vidas en un juego
# sencillo donde el jugador pierde una vida cada vez
# que falla al adivinar el número secreto
# ==================================================

from random import randint


# --------------------------------------------------
# Función generadora de vidas
# vidas: número de vidas del personaje, inicia en 3.
# El ciclo while se repite mientras queden vidas: en
# cada vuelta, yield entrega el mensaje, pausa la
# función y, al volver a llamarla con next(),
# continúa desde ahí restando 1 a vidas. Cuando
# vidas llega a 0, el ciclo termina y se entrega
# el último mensaje: "Game Over"
# --------------------------------------------------
def generador_vidas():
    """
    Genera los mensajes de vidas restantes de un
    personaje hasta llegar a Game Over.

    Parámetros:
        Ninguno

    Devuelve:
        str: el mensaje de vidas restantes cada vez
        que se llama next() ("Te quedan 3 vidas",
        "Te quedan 2 vidas", "Te queda 1 vida" y
        "Game Over")
    """
    vidas = 3
    while vidas > 0:
        # Si queda más de 1 vida usa plural; si queda 1, usa singular
        yield f"Te quedan {vidas} vidas" if vidas > 1 else "Te queda 1 vida"
        vidas -= 1
    yield "Game Over"


# --------------------------------------------------
# Preparar el juego
# perder_vida: objeto generador de vidas.
# numero_secreto: número al azar entre 1 y 10 que el
# jugador debe adivinar.
# intentos: contador de intentos del jugador.
# mensaje: último mensaje de vidas; al iniciar se
# pide el primero con next() para mostrar las 3
# vidas con las que empieza el jugador
# --------------------------------------------------
perder_vida = generador_vidas()
numero_secreto = randint(1, 10)
intentos = 0

print("Adivina el número secreto entre 1 y 10")
mensaje = next(perder_vida)
print(mensaje)


# --------------------------------------------------
# Ciclo del juego
# El ciclo while se repite mientras el mensaje no
# sea "Game Over". En cada vuelta se pide un número
# y se suma 1 a intentos:
# - Si acierta, gana y el ciclo termina con break
# - Si falla, recibe una pista (mayor o menor) y
#   pierde una vida pidiendo el siguiente mensaje
#   con next()
# Resultado esperado (ejemplo, número secreto = 7):
# Adivina el número secreto entre 1 y 10
# Te quedan 3 vidas
# Intento 1 - Escribe un número: 4
# El número secreto es mayor. Te quedan 2 vidas
# Intento 2 - Escribe un número: 7
# ¡Ganaste! Adivinaste en 2 intentos
# --------------------------------------------------
while mensaje != "Game Over":
    intentos += 1
    numero = int(input(f"Intento {intentos} - Escribe un número: "))

    if numero == numero_secreto:
        print(f"¡Ganaste! Adivinaste en {intentos} intentos")
        break

    # Pista para el jugador según su número
    if numero < numero_secreto:
        pista = "El número secreto es mayor."
    else:
        pista = "El número secreto es menor."

    # El jugador falló: pierde una vida
    mensaje = next(perder_vida)
    print(f"{pista} {mensaje}")


# --------------------------------------------------
# Revelar el número secreto si el jugador perdió
# Resultado esperado: El número secreto era: 7
# --------------------------------------------------
if mensaje == "Game Over":
    print(f"El número secreto era: {numero_secreto}")