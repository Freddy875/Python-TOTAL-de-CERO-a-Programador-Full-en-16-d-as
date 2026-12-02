# ==================================================
# Práctica: Probar funciones con unittest - Módulo
# Objetivo: Crear un módulo con una función sencilla
# que convierte un texto a mayúsculas, para después
# comprobar que funciona bien con el programa de
# pruebas prueba.py, que lo importa.
# ==================================================


# --------------------------------------------------
# Definir la función todo_mayusculas
# upper() es un método de los textos que devuelve una
# copia del texto con todas sus letras en mayúsculas;
# el texto original no cambia.
# Por ejemplo:
# todo_mayusculas("hola") devuelve "HOLA"
# --------------------------------------------------
def todo_mayusculas(texto):
    """Convierte un texto a mayúsculas.

    Parámetros:
        texto: el texto que se quiere convertir (texto).

    Devuelve:
        El mismo texto con todas sus letras en mayúsculas (texto).
    """
    return texto.upper()
