# ==================================================
# Práctica Módulo Math 1
# Objetivo: Obtener el logaritmo base 10 del número
# 25 usando el módulo math y guardar el resultado
# en la variable resultado.
# ==================================================

# --------------------------------------------------
# Importación del módulo
# Se importa el módulo math, que contiene funciones
# matemáticas como raíces, potencias y logaritmos.
# --------------------------------------------------
import math

# --------------------------------------------------
# Cálculo del logaritmo base 10
# resultado: guarda el logaritmo decimal de 25,
# que se obtiene con math.log10(). El logaritmo
# base 10 indica a qué potencia hay que elevar 10
# para obtener el número (10 ** 1.3979... = 25).
# --------------------------------------------------
resultado = math.log10(25)

# --------------------------------------------------
# Mostrar el resultado
# Resultado esperado: imprime 1.3979400086720377
# --------------------------------------------------
print(resultado)