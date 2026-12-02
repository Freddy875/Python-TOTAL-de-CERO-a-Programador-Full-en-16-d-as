# ==================================================
# Práctica: Probar funciones con unittest - Pruebas
# Objetivo: Crear una prueba automática que revise
# que la función todo_mayusculas() del módulo
# cambia_texto.py devuelve el resultado correcto,
# usando la librería unittest, para saber al instante
# si la función funciona o si algo se descompuso.
# ==================================================


# --------------------------------------------------
# Importar las librerías
# unittest: viene incluida con Python (no hay que
# instalarla) y sirve para escribir y ejecutar
# pruebas automáticas.
# cambia_texto: es el módulo que se va a probar; para
# importarlo, cambia_texto.py debe estar en la misma
# carpeta que este archivo
# --------------------------------------------------
import unittest
import cambia_texto


# --------------------------------------------------
# Definir la clase ProbarCambiaTexto
# Una clase de pruebas hereda de unittest.TestCase,
# lo que le da los métodos para comprobar resultados,
# como assertEqual().
# Cada método cuyo nombre empieza con test_ es una
# prueba, y unittest las ejecuta todas solo
# --------------------------------------------------
class ProbarCambiaTexto(unittest.TestCase):
    """Clase que agrupa las pruebas del módulo cambia_texto."""

    # ----------------------------------------------
    # Método test_todo_mayusculas
    # assertEqual(a, b) comprueba que a y b sean
    # iguales: si lo son, la prueba pasa; si no, la
    # prueba falla y muestra qué valor se obtuvo y
    # cuál se esperaba.
    # Aquí se espera que "hola" se convierta en "HOLA"
    # ----------------------------------------------
    def test_todo_mayusculas(self):
        """Prueba que todo_mayusculas() convierta el texto a mayúsculas."""
        self.assertEqual(cambia_texto.todo_mayusculas("hola"), "HOLA")


# --------------------------------------------------
# Ejecutar las pruebas
# __name__ vale '__main__' solo cuando este archivo se
# ejecuta directamente (y no cuando otro lo importa).
# unittest.main() busca y ejecuta todas las pruebas.
# Si la prueba pasa, imprime:
# .
# ----------------------------------------------------------------------
# Ran 1 test in 0.000s
#
# OK
# --------------------------------------------------
if __name__ == '__main__':
    unittest.main()
