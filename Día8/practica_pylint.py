"""Práctica de pylint: pide dos números al usuario y muestra su suma."""


def sumar(numero1, numero2):
    """Devuelve la suma de numero1 y numero2."""
    return numero1 + numero2


def pedir_numero(mensaje):
    """Pide un número al usuario hasta que escriba un valor válido."""
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Eso no es un número válido, intenta de nuevo.")


NUMERO1 = pedir_numero("Escribe el primer número: ")
NUMERO2 = pedir_numero("Escribe el segundo número: ")
print(f"La suma es {sumar(NUMERO1, NUMERO2)}")
