# ==================================================
# Proyecto del Día 8: Turnero de farmacia (numeros.py)
# Objetivo: Reunir los generadores de turnos de cada
# área y el decorador que agrega el mensaje antes y
# después del número de turno
# ==================================================


# --------------------------------------------------
# Función generadora de turnos
# letra: inicial del área (P, F o C).
# numero: inicia en 1 y aumenta cada vez que se pide
# un turno. El ciclo while True no termina nunca:
# yield entrega el turno, pausa la función y, al
# volver a llamarla con next(), continúa desde ahí
# sumando 1 a numero
# Resultado esperado: P-1, P-2, P-3...
# --------------------------------------------------
def generar_turnos(letra):
    numero = 1
    while True:
        yield f"{letra}-{numero}"
        numero += 1


# --------------------------------------------------
# Crear un generador por área
# Cada uno lleva su propio conteo independiente
# --------------------------------------------------
perfumeria = generar_turnos("P")
farmacia = generar_turnos("F")
cosmetica = generar_turnos("C")


# --------------------------------------------------
# Decorador: decorar_turno
# Recibe una función que devuelve un turno y regresa
# otra función que imprime el texto antes y después
# del número. Así el mensaje se escribe una sola vez
# para las tres áreas
# --------------------------------------------------
def decorar_turno(funcion):

    # Función interna que envuelve a la función original
    def otra_funcion():
        print("\nSu turno es:")
        print(funcion())
        print("Aguarde y será atendido")

    # Se devuelve la función interna (sin paréntesis, no se ejecuta aquí)
    return otra_funcion


# --------------------------------------------------
# Funciones de turno por área
# Cada una pide el siguiente turno a su generador
# con next(). @decorar_turno equivale a escribir:
# turno_perfumeria = decorar_turno(turno_perfumeria)
# --------------------------------------------------
@decorar_turno
def turno_perfumeria():
    return next(perfumeria)


@decorar_turno
def turno_farmacia():
    return next(farmacia)


@decorar_turno
def turno_cosmetica():
    return next(cosmetica)
