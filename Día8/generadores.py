# ==================================================
# Práctica: Generador de turnos
# Objetivo: Simular la máquina de turnos de un banco,
# que entrega un número nuevo solo cuando se pide
# ==================================================


# --------------------------------------------------
# Función generadora de turnos
# Crea los turnos uno por uno con yield, sin guardar
# una lista completa en memoria
# --------------------------------------------------
def generar_turnos(letra):
    numero = 1
    # Ciclo infinito: la máquina nunca se queda sin turnos
    while True:
        # yield entrega el turno y pausa la función aquí
        yield f"{letra}-{numero:03d}"
        # Al volver a pedir un turno, continúa desde aquí
        numero += 1


# --------------------------------------------------
# Crear un generador por tipo de servicio
# Cada uno lleva su propio conteo independiente
# --------------------------------------------------
caja = generar_turnos("C")
ejecutivo = generar_turnos("E")


# --------------------------------------------------
# Atención a clientes
# Se pide al usuario el servicio y se entrega el
# siguiente turno con next()
# --------------------------------------------------
servicio = input("¿Caja (C), Ejecutivo (E) o Salir (S)? ").upper()

# Se repite mientras el usuario no elija salir
while servicio != "S":
    if servicio == "C":
        print(f"Su turno es: {next(caja)}")
    elif servicio == "E":
        print(f"Su turno es: {next(ejecutivo)}")
    else:
        print("Opción no válida")
    servicio = input("¿Caja (C), Ejecutivo (E) o Salir (S)? ").upper()