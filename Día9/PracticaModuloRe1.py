# ==============================================================
# PRÁCTICA MÓDULO RE 1 - Verificar email
# Objetivo: Crear una función que compruebe si una dirección de
# email contiene "@" entre el usuario y el dominio, y termina en
# ".com" (aceptando también un dominio adicional como ".com.br").
# ==============================================================

import re

# --------------------------------------------------------------
# Función verificar_email
# Recibe un email como argumento, lo compara con un patrón y
# muestra "Ok" si es correcto o un mensaje de error si no lo es.
# Devuelve True o False para que el ciclo sepa si debe repetir.
# --------------------------------------------------------------
def verificar_email(email):
    # Patrón del email:
    # ^            -> inicio del texto
    # [^@]+        -> uno o más caracteres que no sean "@" (usuario)
    # @            -> la arroba obligatoria
    # [^@]+        -> uno o más caracteres que no sean "@" (dominio)
    # \.(com)      -> el texto ".com"
    # (\.[a-z]{2})? -> opcional: punto y 2 letras (ej. ".br")
    # $            -> fin del texto
    patron = r'^[^@]+@[^@]+\.(com)(\.[a-z]{2})?$'

    # Si el email coincide con el patrón, es válido
    if re.match(patron, email):
        print("Correo electrónico válido")
        return True
    # Si no coincide, se avisa al usuario
    else:
        print("La dirección de email es incorrecta")
        return False

# --------------------------------------------------------------
# Prueba de la función
# Se pide un email al usuario hasta que escriba uno correcto.
# Cada intento incorrecto muestra el mensaje de error.
# --------------------------------------------------------------
while True:
    # Pedir el email al usuario
    correo = input("Escribe una dirección de email: ")

    # Si la función devuelve True, el correo es correcto y se
    # sale del ciclo con break; si no, se vuelve a pedir
    if verificar_email(correo):
        break