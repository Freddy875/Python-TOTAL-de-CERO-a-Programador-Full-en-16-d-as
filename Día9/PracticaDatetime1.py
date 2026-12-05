# ==================================================
# Práctica Módulo Datetime 1
# Objetivo: Crear un objeto fecha llamado mi_fecha
# que almacene el día 3 de febrero de 1999
# ==================================================

# --------------------------------------------------
# Importar módulo
# Traemos la clase date del módulo datetime, que
# sirve para crear y trabajar con fechas
# --------------------------------------------------
from datetime import date

# --------------------------------------------------
# Crear la fecha
# date recibe los datos en orden: año, mes, día
# --------------------------------------------------
mi_fecha = date(1999, 2, 3)

# --------------------------------------------------
# Mostrar resultado
# Imprimimos la fecha con un mensaje para el usuario
# (Python la muestra en formato año-mes-día)
# --------------------------------------------------
print(f"La fecha guardada es: {mi_fecha}")