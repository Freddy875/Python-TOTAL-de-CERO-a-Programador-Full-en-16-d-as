# ==============================================================
# PRÁCTICA MÓDULO RE 2 - Verificar saludo
# Objetivo: Crear una función que verifique si una frase
# entregada como argumento inicia con la palabra "Hola".
# Caso real: un bot de atención al cliente que pide al cliente
# iniciar su mensaje con un saludo antes de atenderlo.
# ==============================================================

import re

# --------------------------------------------------------------
# Función verificar_saludo
# Recibe una frase, revisa si empieza con "Hola" y avisa al
# cliente si su saludo fue recibido o si le faltó saludar.
# Devuelve True o False para que el ciclo sepa si debe repetir.
# --------------------------------------------------------------
def verificar_saludo(frase):
    # Patrón del saludo:
    # ^     -> inicio del texto
    # Hola  -> la palabra "Hola" exacta (con mayúscula)
    # \b    -> límite de palabra: evita aceptar "Holanda"
    if re.match(r'^Hola\b', frase):
        print("Saludo recibido. Estamos revisando tu mensaje...")
        return True
    # Si la frase no empieza con "Hola", se avisa al usuario
    else:
        print("No has saludado")
        return False

# --------------------------------------------------------------
# Bot de atención al cliente
# Pide al cliente su mensaje hasta que empiece con "Hola".
# Cuando saluda, el bot responde y confirma el mensaje recibido.
# --------------------------------------------------------------
print("Bienvenido al soporte de Tienda Jaguar")

while True:
    # Pedir el mensaje al cliente
    mensaje = input("Escribe tu mensaje (empieza saludando): ")

    # Si el mensaje empieza con "Hola", se sale del ciclo con
    # break; si no, se vuelve a pedir
    if verificar_saludo(mensaje):
        break

# Respuesta del bot con el mensaje que escribió el cliente
print("¡Hola! Gracias por escribirnos.")
print(f"Recibimos tu mensaje: {mensaje}")
print("Un asesor te atenderá en breve.")