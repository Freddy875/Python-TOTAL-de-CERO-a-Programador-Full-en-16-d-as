import re

def verificar_cp(cp):
    patron = r'^[A-Za-z0-9]{2}[0-9]{4}$'
    if re.match(patron, cp):
        print("Ok")
    else:
        print("El código postal ingresado no es correcto")