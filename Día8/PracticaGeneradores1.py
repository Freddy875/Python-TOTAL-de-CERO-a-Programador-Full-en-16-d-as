# ==================================================
# Práctica: Generador de folios de tickets
# Objetivo: Simular la caja de una tienda que asigna
# un folio consecutivo e infinito a cada venta,
# iniciando desde el 1
# ==================================================


# --------------------------------------------------
# Función generadora de folios
# folio: número actual del ticket, inicia en 1.
# El ciclo while True nunca termina: en cada vuelta,
# yield entrega el folio con formato, pausa la
# función y, al llamarla otra vez con next(),
# continúa desde ahí sumando 1 al folio
# --------------------------------------------------
def generador_folios():
    """
    Genera folios de ticket consecutivos de forma infinita.

    Parámetros:
        Ninguno

    Devuelve:
        str: el siguiente folio con formato
        (TICKET-0001, TICKET-0002, ...) cada vez que
        se llama next()
    """
    folio = 1
    while True:
        # :04d rellena con ceros hasta 4 dígitos
        yield f"TICKET-{folio:04d}"
        folio += 1


# --------------------------------------------------
# Crear el generador
# caja: objeto generador; todavía no produce ningún
# folio hasta que se le pide con next()
# --------------------------------------------------
caja = generador_folios()


# --------------------------------------------------
# Registrar las ventas del día (salida restringida)
# ventas: cuántas ventas se hicieron en el día.
# Como el generador es infinito, el ciclo for con
# range() limita cuántos folios se piden; en cada
# vuelta se imprime el folio de la venta
# Resultado esperado (si ventas = 3):
# Venta registrada con folio TICKET-0001
# Venta registrada con folio TICKET-0002
# Venta registrada con folio TICKET-0003
# --------------------------------------------------
ventas = int(input("¿Cuántas ventas se hicieron hoy? "))

for venta in range(ventas):
    print(f"Venta registrada con folio {next(caja)}")