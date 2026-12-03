# ==================================================
# Práctica Módulo Collections 1
# Objetivo: aplicar un Counter (contador) sobre una
# lista de números y guardarlo en la variable contador
# ==================================================

# --------------------------------------------------
# Importación de módulos
# Counter: clase del módulo collections que cuenta
# cuántas veces aparece cada elemento de un iterable
# --------------------------------------------------
from collections import Counter

# --------------------------------------------------
# Lista de números
# lista: números enteros, algunos repetidos, sobre
# los que se aplicará el conteo
# --------------------------------------------------
lista = [1, 2, 3, 6, 7, 1, 2, 4, 5, 5, 5, 5, 3, 2, 6, 7]

# --------------------------------------------------
# Conteo de elementos
# contador: objeto Counter que guarda cada número
# como clave y las veces que aparece como valor
# Resultado esperado (contenido de contador, no se
# imprime):
# Counter({5: 4, 2: 3, 1: 2, 3: 2, 6: 2, 7: 2, 4: 1})
# --------------------------------------------------
contador = Counter(lista)
print(contador)