# ==============================================================
# PRÁCTICA MÓDULO RE 3 - Verificar ID de empleado
# Objetivo: Crear una función que compruebe si un código tiene
# 2 caracteres alfanuméricos seguidos de 4 números
# (ejemplo: TI1234).
# Caso real: registro de entrada en una oficina, donde el
# empleado escribe su ID (2 caracteres del área + 4 números).
# ==============================================================

import re

# --------------------------------------------------------------
# Función verificar_id
# Recibe un ID de empleado, lo compara con el patrón y avisa al
# usuario si es válido o si está mal escrito.
# Devuelve True o False para que el ciclo sepa si debe repetir.
# --------------------------------------------------------------
def verificar_id(id_empleado):
    # Patrón del ID de empleado:
    # ^              -> inicio del texto
    # [A-Za-z0-9]{2} -> 2 caracteres del área: letras o números
    # [0-9]{4}       -> 4 números del empleado
    # $              -> fin del texto (no acepta caracteres extra)
    patron = r'^[A-Za-z0-9]{2}[0-9]{4}$'

    # Si el ID coincide con el patrón, es válido
    if re.match(patron, id_empleado):
        print(f"ID {id_empleado} válido. Acceso permitido.")
        return True
    # Si no coincide, se avisa al usuario
    else:
        print("El ID ingresado no es correcto. Debe tener 2 caracteres y 4 números.")
        return False

# --------------------------------------------------------------
# Registro de entrada a la oficina
# Pide el ID hasta que el empleado escriba uno válido.
# Después confirma su registro de entrada.
# --------------------------------------------------------------
print("Control de acceso - Oficina")

while True:
    # Pedir el ID al empleado
    codigo = input("Escribe tu ID de empleado (ej. TI1234): ")

    # Si el ID es válido, se sale del ciclo con break;
    # si no, se vuelve a pedir
    if verificar_id(codigo):
        break

# Confirmación del registro con el ID del empleado
print(f"Entrada registrada para el empleado {codigo}.")
print("¡Que tengas un buen día de trabajo!")