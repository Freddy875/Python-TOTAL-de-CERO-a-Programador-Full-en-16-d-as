# ==================================================
# Práctica Módulo Math 2
# Objetivo: Pedir un número al usuario, validar que
# sea 0 o mayor, obtener su raíz cuadrada con
# math.sqrt() y calcular el área de un círculo
# usando ese número como radio con la constante
# math.pi.
# ==================================================

# --------------------------------------------------
# Importación del módulo
# Se importa el módulo math, que contiene funciones
# matemáticas y constantes como pi.
# --------------------------------------------------
import math

# --------------------------------------------------
# Solicitud del número al usuario
# Se le indica al usuario qué operaciones hace el
# programa.
# numero: guarda el número que escribe el usuario,
# convertido a float para poder hacer los cálculos.
# --------------------------------------------------
print("Este programa calcula la raíz cuadrada de un número")
print("y el área de un círculo usando ese número como radio")
numero = float(input("Escribe un número mayor o igual a 0: "))

# --------------------------------------------------
# Validación del número
# El ciclo while se repite mientras el número sea
# negativo: muestra un aviso y vuelve a pedir el
# número. Cuando el usuario escribe 0 o un número
# mayor, el ciclo termina y el programa continúa.
# --------------------------------------------------
while numero < 0:
    print("El número no puede ser negativo, intenta de nuevo")
    numero = float(input("Escribe un número mayor o igual a 0: "))

# --------------------------------------------------
# Cálculo de la raíz cuadrada
# raiz: guarda la raíz cuadrada del número, que se
# obtiene con math.sqrt().
# --------------------------------------------------
raiz = math.sqrt(numero)

# --------------------------------------------------
# Cálculo del área del círculo
# math.pi: constante que guarda el valor de pi
# (3.141592653589793).
# area: guarda el área del círculo con la fórmula
# pi por el radio al cuadrado (math.pi * numero ** 2).
# --------------------------------------------------
area = math.pi * numero ** 2

# --------------------------------------------------
# Mostrar los resultados
# Resultado esperado: si el usuario escribe -5 y
# después 4, imprime:
# El número no puede ser negativo, intenta de nuevo
# La raíz cuadrada de 4.0 es: 2.0
# El área de un círculo con radio 4.0 es: 50.26548245743669
# --------------------------------------------------
print(f"La raíz cuadrada de {numero} es: {raiz}")
print(f"El área de un círculo con radio {numero} es: {area}")