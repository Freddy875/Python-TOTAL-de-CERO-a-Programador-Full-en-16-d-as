import re

def verificar_saludo(frase):
    if re.match(r'^Hola\b', frase):
        print("Ok")
    else:
        print("No has saludado")
