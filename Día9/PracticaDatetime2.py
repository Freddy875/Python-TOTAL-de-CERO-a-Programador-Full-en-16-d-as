# ==================================================
# Práctica Módulo Datetime 2
# Objetivo: crear un objeto en la variable hoy que
# siempre almacene la fecha actual al ejecutarse
# ==================================================

# --------------------------------------------------
# Importar módulo
# Traemos la clase date del módulo datetime, que
# sirve para crear y trabajar con fechas
# --------------------------------------------------
from datetime import date

# --------------------------------------------------
# Obtener la fecha actual
# date.today() toma la fecha del sistema en el
# momento en que se ejecuta el programa, por eso
# cambia cada día
# --------------------------------------------------
hoy = date.today()

# --------------------------------------------------
# Mostrar resultado
# Imprimimos la fecha de hoy con un mensaje para el
# usuario (Python la muestra en formato año-mes-día)
# --------------------------------------------------
print(f"La fecha de hoy es: {hoy}")