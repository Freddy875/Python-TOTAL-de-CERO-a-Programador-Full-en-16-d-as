# ==================================================
# Práctica Módulo Math 1
# Objetivo: Pedir un número al usuario, obtener su
# logaritmo base 10 usando el módulo math y guardar
# el resultado en la variable resultado.
# ==================================================

# --------------------------------------------------
# Importación del módulo
# Se importa el módulo math, que contiene funciones
# matemáticas como raíces, potencias y logaritmos.
# --------------------------------------------------
import math

# --------------------------------------------------
# Solicitud del número al usuario
# Se le indica al usuario que el programa calcula
# el logaritmo base 10.
# numero: guarda el número que escribe el usuario,
# convertido a float para poder hacer el cálculo.
# --------------------------------------------------
print("Este programa calcula el logaritmo base 10 de un número")
numero = float(input("Escribe un número mayor que 0: "))

# --------------------------------------------------
# Cálculo del logaritmo base 10
# resultado: guarda el logaritmo decimal del número,
# que se obtiene con math.log10(). El logaritmo
# base 10 indica a qué potencia hay que elevar 10
# para obtener el número (10 ** 1.3979... = 25).
# --------------------------------------------------
resultado = math.log10(numero)

# --------------------------------------------------
# Mostrar el resultado
# Resultado esperado: si el usuario escribe 25,
# imprime 1.3979400086720377
# --------------------------------------------------
print(resultado)