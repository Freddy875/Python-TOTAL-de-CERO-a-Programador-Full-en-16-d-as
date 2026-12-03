# ==================================================
# Proyecto del Día 8: Turnero de farmacia (principal)
# Objetivo: Preguntar al cliente a qué área desea ir,
# darle su número de turno y repetir el proceso
# mientras lleguen nuevos clientes
# ==================================================

import numeros


# --------------------------------------------------
# Función: elegir_area
# Muestra las áreas, pide al cliente que elija una y
# entrega el turno con la función decorada del
# módulo numeros. Si la opción no existe, la vuelve
# a pedir
# --------------------------------------------------
def elegir_area():
    print("\n¿A qué área desea dirigirse?")
    print("[P] Perfumería")
    print("[F] Farmacia")
    print("[C] Cosmética")

    area = input("Elija una opción: ").upper()

    # Se repite mientras la opción no sea válida
    while area not in ["P", "F", "C"]:
        print("Opción no válida")
        area = input("Elija una opción (P, F o C): ").upper()

    if area == "P":
        numeros.turno_perfumeria()
    elif area == "F":
        numeros.turno_farmacia()
    else:
        numeros.turno_cosmetica()


# --------------------------------------------------
# Función: otro_turno
# Pregunta si se quiere sacar otro turno (simula que
# llega un nuevo cliente). Devuelve True si la
# respuesta es S y False si es N
# --------------------------------------------------
def otro_turno():
    respuesta = input("\n¿Desea sacar otro turno? (S/N): ").upper()

    # Se repite mientras la respuesta no sea S ni N
    while respuesta not in ["S", "N"]:
        respuesta = input("Responda S o N: ").upper()

    return respuesta == "S"


# --------------------------------------------------
# Programa principal
# Da el primer turno y sigue dando turnos mientras
# otro_turno() devuelva True
# Resultado esperado (ejemplo):
# Elija una opción: c
# Su turno es:
# C-1
# Aguarde y será atendido
# --------------------------------------------------
print("===== BIENVENIDO A LA FARMACIA =====")

elegir_area()

while otro_turno():
    elegir_area()

print("\nGracias por su visita")
