# ==================================================
# Proyecto: Calendario anual
# Objetivo: pedir un año al usuario, validarlo y
# mostrar el calendario completo, de enero a
# diciembre, en formato de tabla, usando un
# generador para crear las semanas una por una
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
# Generador de semanas
# Recibe un año y un mes, y entrega (yield) una
# semana a la vez como texto. Así no se guarda todo
# el mes en memoria: cada semana se crea solo cuando
# el ciclo for la pide
# --------------------------------------------------
def generar_semanas(anio, numero_mes):

    # Fecha del día 1 del mes
    primer_dia = date(anio, numero_mes, 1)

    # Cuántos días tiene el mes
    # Diciembre siempre tiene 31; para los demás, restamos
    # el día 1 del mes siguiente menos el día 1 de este mes
    # y .days convierte esa diferencia en número de días
    if numero_mes == 12:
        total_dias = 31
    else:
        total_dias = (date(anio, numero_mes + 1, 1) - primer_dia).days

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
        # entregamos la fila y empezamos una nueva
        if date(anio, numero_mes, dia).weekday() == 6:
            yield fila
            fila = ""

    # Si quedaron días sin entregar (la última semana no
    # terminó en domingo), los entregamos aquí
    if fila != "":
        yield fila


# --------------------------------------------------
# Instrucciones al usuario
# Explicamos qué hace el programa y qué debe escribir
# --------------------------------------------------
print("=========== CALENDARIO ANUAL ===========")
print("Escribe un año y te mostraré su calendario")
print("completo, de enero a diciembre.")
print("El año debe ser un número entre 1 y 9999.")
print("========================================")

# --------------------------------------------------
# Pedir y validar el año
# El ciclo while se repite hasta que el usuario
# escriba un año válido. try intenta convertir el
# texto a número; si no se puede, except muestra un
# aviso y vuelve a preguntar
# --------------------------------------------------
while True:
    try:
        anio = int(input("\nEscribe un año: "))

        # El número es válido, pero revisamos que esté en el
        # rango que acepta date (de 1 a 9999)
        if anio < 1 or anio > 9999:
            print("El año debe estar entre 1 y 9999. Intenta de nuevo.")
        else:
            break

    except ValueError:
        print("Eso no es un año válido. Escribe solo números, por ejemplo: 1996")

print(f"\n========= Calendario del año {anio} =========")

# --------------------------------------------------
# Mostrar el calendario
# Por cada mes imprimimos su nombre y el encabezado,
# y luego pedimos al generador las semanas una por una
# --------------------------------------------------
for numero_mes in range(1, 13):

    # Título del mes y encabezado de la tabla
    # (nombres_meses[numero_mes - 1] porque la lista empieza en 0)
    print(f"\n{nombres_meses[numero_mes - 1]}")
    print(encabezado)

    # Cada vuelta del ciclo le pide al generador la siguiente semana
    for semana in generar_semanas(anio, numero_mes):
        print(semana)