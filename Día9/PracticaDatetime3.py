# ==================================================
# Práctica Módulo Datetime 3
# Objetivo: Guardar en la variable minutos solo los
# minutos de la hora actual
# ==================================================

# --------------------------------------------------
# Importar módulo
# Traemos la clase datetime del módulo datetime, que
# trabaja con fecha y hora juntas
# --------------------------------------------------
from datetime import datetime

# --------------------------------------------------
# Obtener los minutos actuales
# datetime.now() toma la fecha y hora del momento en
# que se ejecuta, y .minute extrae solo los minutos
# (por ejemplo, a las 20:43:17 guarda 43)
# --------------------------------------------------
minutos = datetime.now().minute

# --------------------------------------------------
# Mostrar resultado
# Imprimimos los minutos con un mensaje para el
# usuario
# --------------------------------------------------
print(f"Van {minutos} minutos de la hora actual")