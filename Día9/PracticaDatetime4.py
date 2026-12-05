# ==================================================
# Proyecto: Calendario anual
# Objetivo: Pedir un año al usuario y mostrar el
# calendario completo, de enero a diciembre, en
# formato de tabla
# ==================================================

# --------------------------------------------------
# Importar módulo
# Traemos la clase date del módulo datetime para
# crear fechas y saber en qué día de la semana caen
# --------------------------------------------------
from datetime import date

# --------------------------------------------------
# Datos fijos
# Lista con los nombres de los meses (posición 0 =
# enero) y el encabezado con los días de la semana
# --------------------------------------------------
nombres_meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
                 "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
encabezado = "Lu Ma Mi Ju Vi Sa Do"

# --------------------------------------------------
# Pedir el año
# El usuario escribe el año y lo convertimos a número
# con int para poder usarlo en las fechas
# --------------------------------------------------
anio = int(input("Escribe un año: "))

print(f"\n===== Calendario del año {anio} =====")

# --------------------------------------------------
# Recorrer los 12 meses
# Por cada mes calculamos cuántos días tiene, en qué
# día de la semana empieza y lo imprimimos como tabla
# --------------------------------------------------
for numero_mes in range(1, 13):

    # Fecha del día 1 del mes que estamos recorriendo
    primer_dia = date(anio, numero_mes, 1)

    # Fecha del día 1 del mes siguiente
    # (si es diciembre, el siguiente es enero del otro año)
    if numero_mes == 12:
        mes_siguiente = date(anio + 1, 1, 1)
    else:
        mes_siguiente = date(anio, numero_mes + 1, 1)

    # Restar dos fechas da la diferencia entre ellas;
    # .days la convierte en número de días del mes
    total_dias = (mes_siguiente - primer_dia).days

    # Título del mes y encabezado de la tabla
    # (nombres_meses[numero_mes - 1] porque la lista empieza en 0)
    print(f"\n{nombres_meses[numero_mes - 1]}")
    print(encabezado)

    # .weekday() regresa el día de la semana como número:
    # 0 = lunes ... 6 = domingo. Dejamos 3 espacios por cada
    # día vacío antes del día 1 para que quede en su columna
    fila = "   " * primer_dia.weekday()

    # Ciclo por cada día del mes
    for dia in range(1, total_dias + 1):

        # Si el día tiene un solo dígito le ponemos un espacio
        # antes, para que todas las columnas tengan el mismo ancho
        if dia < 10:
            fila += " " + str(dia) + " "
        else:
            fila += str(dia) + " "

        # Si el día cae en domingo (6), la semana terminó:
        # imprimimos la fila y empezamos una nueva
        if date(anio, numero_mes, dia).weekday() == 6:
            print(fila)
            fila = ""

    # Si quedaron días sin imprimir (la última semana no
    # terminó en domingo), los imprimimos aquí
    if fila != "":
        print(fila)