# ==================================================
# Proyecto del Día 8: Turnero de farmacia (principal)
# Objetivo: Preguntar al cliente a qué área desea ir,
# darle su número de turno y repetir el proceso
# mientras lleguen nuevos clientes
# ==================================================

import numeros


# --------------------------------------------------
# Función: elegir_area
# Muestra las áreas y pide al cliente el número de
# la que desea. try/except atrapa el ValueError que
# lanza int() si escribe letras o deja vacío; si el
# número no es 1, 2 o 3 también se vuelve a pedir.
# Con un número válido se entrega el turno con la
# función decorada del módulo numeros
# --------------------------------------------------
def elegir_area():
    print("\n¿A qué área desea dirigirse?")
    print("[1] Perfumería")
    print("[2] Farmacia")
    print("[3] Cosmética")

    # Se repite hasta que el cliente elija una opción válida
    while True:
        try:
            area = int(input("Elija una opción (1, 2 o 3): "))
        except ValueError:
            print("Debe escribir un número")
        else:
            if area in [1, 2, 3]:
                break
            print("Esa opción no existe")

    if area == 1:
        numeros.turno_perfumeria()
    elif area == 2:
        numeros.turno_farmacia()
    else:
        numeros.turno_cosmetica()


# --------------------------------------------------
# Función: otro_turno
# Pregunta si se quiere sacar otro turno (simula que
# llega un nuevo cliente). strip() quita espacios y
# lower() pasa a minúsculas, así se acepta Sí, SI,
# si, sí, s, No, NO, no o n. Devuelve True si la
# respuesta es sí y False si es no
# --------------------------------------------------
def otro_turno():
    respuesta = input("\n¿Desea sacar otro turno? (sí/no): ").strip().lower()

    # Se repite mientras la respuesta no sea ni sí ni no
    while respuesta not in ["sí", "si", "s", "no", "n"]:
        respuesta = input("Responda sí o no: ").strip().lower()

    return respuesta in ["sí", "si", "s"]


# --------------------------------------------------
# Programa principal
# Da el primer turno y sigue dando turnos mientras
# otro_turno() devuelva True
# Resultado esperado (ejemplo):
# Elija una opción (1, 2 o 3): 3
# Su turno es:
# C-1
# Aguarde y será atendido
# --------------------------------------------------
print("===== BIENVENIDO A LA FARMACIA =====")

elegir_area()

while otro_turno():
    elegir_area()

print("\nGracias por su visita")
