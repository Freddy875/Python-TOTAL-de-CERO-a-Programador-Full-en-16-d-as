# ==================================================
# Práctica Módulo Math 3
# Objetivo: Pedir un número entero al usuario,
# validar que sea 0 o mayor y obtener su factorial
# con el método math.factorial().
# ==================================================

# --------------------------------------------------
# Importación del módulo
# Se importa el módulo math, que contiene funciones
# matemáticas como raíces, logaritmos y factoriales.
# --------------------------------------------------
import math

# --------------------------------------------------
# Solicitud y validación del número
# Se le indica al usuario qué operación hace el
# programa.
# numero: empieza en -1 para que el ciclo while se
# ejecute al menos una vez y le pida el número al
# usuario.
# El ciclo while se repite mientras el número sea
# negativo: pide el número, lo convierte a int y,
# si es negativo, avisa que no se puede obtener su
# factorial y vuelve a pedirlo. Cuando el usuario
# escribe 0 o un número mayor, el ciclo termina y
# el programa continúa.
# --------------------------------------------------
print("Este programa calcula el factorial de un número entero")
numero = -1

while numero < 0:
    numero = int(input("Escribe un número entero mayor o igual a 0: "))
    if numero < 0:
        print("No se puede obtener el factorial de un número negativo, intenta de nuevo")

# --------------------------------------------------
# Cálculo del factorial
# resultado: guarda el factorial del número, que se
# obtiene con math.factorial(). El factorial
# multiplica el número por todos los enteros
# positivos menores que él
# (7 * 6 * 5 * 4 * 3 * 2 * 1).
# --------------------------------------------------
resultado = math.factorial(numero)

# --------------------------------------------------
# Mostrar el resultado
# Resultado esperado: si el usuario escribe -3 y
# después 7, imprime:
# No se puede obtener el factorial de un número negativo, intenta de nuevo
# El factorial de 7 es: 5040
# --------------------------------------------------
print(f"El factorial de {numero} es: {resultado}")