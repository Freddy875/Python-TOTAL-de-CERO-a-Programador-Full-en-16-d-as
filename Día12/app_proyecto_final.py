# ==================================================
# Práctica: Proyecto final - Tracker de Finanzas Personales
# Objetivo: Crear una aplicación web con Streamlit que
# permita registrar gastos e ingresos mediante un
# formulario, guardar cada operación en la memoria de
# la sesión y mostrar las operaciones acumuladas.
# ==================================================

# --------------------------------------------------
# Importar las librerías Streamlit y pandas
# Streamlit permite crear aplicaciones web solo con
# Python; as st le asigna el alias st para escribir
# menos. pandas organiza los datos en tablas.
# Para abrir la aplicación en el navegador, se escribe
# en la terminal, dentro de la carpeta Día12:
# streamlit run app_proyecto_final.py
# --------------------------------------------------
import streamlit as st
import pandas as pd

# --------------------------------------------------
# Crear la lista de categorías
# categorías guarda las opciones que se mostrarán en
# la lista desplegable del formulario. Es una variable
# global porque su contenido no cambia
# --------------------------------------------------
categorías = ["Comida", "Transporte", "Entretenimiento", "Salud", "Educación", "Hogar", "Otros"]


# --------------------------------------------------
# Función: preparar la memoria de la sesión
# Streamlit ejecuta todo el archivo de nuevo cada vez
# que el usuario envía el formulario, y las variables
# normales se reinician; st.session_state conserva los
# datos mientras la página siga abierta.
# transacciones es la lista que guarda las operaciones;
# if la crea vacía solo la primera vez, para no borrar
# lo que ya se registró. El nombre entre comillas debe
# ser idéntico al que se usa después del punto,
# incluyendo mayúsculas y minúsculas
# --------------------------------------------------
def inicializar_estado():
    if "transacciones" not in st.session_state:
        st.session_state.transacciones = []


# --------------------------------------------------
# Función: mostrar el formulario y guardar la operación
# with agrupa los campos dentro de st.form(), que
# espera a que se presione el botón para enviar todos
# los datos juntos; el texto que recibe es el
# identificador del formulario y no se ve en la página.
# descripcion: texto que escribe el usuario;
# placeholder es la ayuda que se ve en el campo vacío.
# monto: número decimal; min_value impide negativos,
# step es lo que suma o resta cada clic y format
# muestra dos decimales.
# fecha: día elegido en el calendario; por defecto, hoy.
# categoria: opción elegida de la lista categorías.
# tipo: Gasto o Ingreso; horizontal=True muestra las
# opciones una al lado de la otra.
# enviado: vale True solo cuando se presiona Enviar
# --------------------------------------------------
def mostrar_formulario():
    with st.form("nueva_transacción:"):

        descripcion = st.text_input("Descripción del gasto/ingreso:", placeholder="Escribe la descripción de la operación")
        # st.write("Escribirste: ", description)

        monto = st.number_input("Monto:", min_value=0.0, step=1.0, format="%.2f")

        fecha = st.date_input("Fecha de la operación:")

        categoria = st.selectbox("Categoría:", categorías)

        tipo = st.radio("Tipo", ["Gasto", "Ingreso"], horizontal=True)

        enviado = st.form_submit_button("Enviar")

    # --------------------------------------------------
    # Guardar la operación
    # Si se presionó Enviar, append() agrega al final de la
    # lista un diccionario con los datos del formulario.
    # Las llaves { } crean el diccionario: cada clave (el
    # nombre del dato) se une a su valor con dos puntos.
    # st.success() muestra un aviso en verde; se ve:
    # Transaccion agregada con éxito
    # --------------------------------------------------
    if enviado:
        st.session_state.transacciones.append({"descripcion": descripcion,
                                              "monto": monto,
                                              "fecha": fecha,
                                              "categoria": categoria,
                                              "tipo": tipo
                                              })

        st.success("Transaccion agregada con éxito")


# --------------------------------------------------
# Función: mostrar las operaciones acumuladas
# st.subheader() muestra el subtítulo. Si la lista
# transacciones tiene datos, pd.DataFrame() la convierte
# en una tabla y st.dataframe() la muestra; si está
# vacía, st.info() muestra un mensaje informativo.
# Resultado esperado: por ejemplo, una fila con Tacos,
# 85, la fecha elegida, Comida y Gasto
# --------------------------------------------------
def mostrar_transacciones():
    st.subheader("Transacciones registradas:")

    if st.session_state.transacciones:
        df = pd.DataFrame(st.session_state.transacciones)
        st.dataframe(df)
        # st.table(df)
    else:
        st.info("No hay transacciones registradas")


# --------------------------------------------------
# Función: calcular y mostrar el resumen
# Si la lista transacciones está vacía, st.info()
# muestra un aviso y return termina la función.
# ingresos y gastos: listas con los montos de cada tipo.
# sum() suma los montos y len() cuenta cuántos hay.
# gasto_promedio: vale 0 si no hay gastos, para no
# dividir entre cero.
# st.columns(4) crea cuatro columnas en una sola fila y
# st.metric() muestra un nombre con su valor; :.2f
# muestra dos decimales.
# delta: cambio que se ve debajo del valor, con flecha
# hacia arriba o, si empieza con -, hacia abajo; None no
# muestra nada. [-1] toma el último elemento de la lista,
# es decir, la operación más reciente.
# delta_color="inverse" invierte los colores: en Gastos,
# subir se ve en rojo.
# Resultado esperado: con ingresos de 100 y 45 y un gasto
# de 30, se ve: Ingresos $145.00 (sube $45.00), Gastos
# $30.00 (sube $30.00), Balance $115.00 (baja $30.00) y
# Gasto promedio $30.00
# --------------------------------------------------
def mostrar_resumen():
    if not st.session_state.transacciones:
        st.info("Aún no hay transacciones. Registra la primera para ver tu resumen")
        return

    ingresos = [t["monto"] for t in st.session_state.transacciones if t["tipo"] == "Ingreso"]
    gastos = [t["monto"] for t in st.session_state.transacciones if t["tipo"] == "Gasto"]

    total_ingresos = sum(ingresos)
    total_gastos = sum(gastos)
    balance = total_ingresos - total_gastos
    gasto_promedio = total_gastos / len(gastos) if gastos else 0

    cambio_ingresos = f"${ingresos[-1]:.2f}" if ingresos else None
    cambio_gastos = f"${gastos[-1]:.2f}" if gastos else None

    ultima = st.session_state.transacciones[-1]
    if ultima["tipo"] == "Ingreso":
        cambio_balance = f"${ultima['monto']:.2f}"
    else:
        cambio_balance = f"-${ultima['monto']:.2f}"

    col_ingresos, col_gastos, col_balance, col_promedio = st.columns(4)

    with col_ingresos:
        st.metric("Ingresos", f"${total_ingresos:.2f}", delta=cambio_ingresos)

    with col_gastos:
        st.metric("Gastos", f"${total_gastos:.2f}", delta=cambio_gastos, delta_color="inverse")

    with col_balance:
        st.metric("Balance", f"${balance:.2f}", delta=cambio_balance)

    with col_promedio:
        st.metric("Gasto promedio", f"${gasto_promedio:.2f}")


# --------------------------------------------------
# Función: analizar los gastos con dos gráficos
# gastos_por_categoria y gastos_por_fecha: diccionarios
# vacíos al inicio; cada clave es una categoría o una
# fecha, y su valor es el total gastado.
# for recorre las operaciones una por una e if deja pasar
# solo las de tipo Gasto; los ingresos se ignoran.
# get(clave, 0) busca el total acumulado de esa clave; si
# aún no existe, devuelve 0. A ese total se le suma el
# monto y el resultado se guarda en la misma clave.
# Si no hubo gastos, el diccionario queda vacío: st.info()
# muestra un aviso y return termina la función.
# pd.DataFrame() forma una tabla de dos columnas: keys()
# da las claves, values() los totales y list() convierte
# cada grupo en una lista.
# st.bar_chart() dibuja barras y st.line_chart() una
# línea; x es la columna del eje horizontal e y la del
# eje vertical. La línea necesita gastos en al menos dos
# fechas distintas para poder verse.
# Resultado esperado: con gastos de 85 en Comida y 30 en
# Transporte el día 1, y 15 en Comida el día 2, se ve:
# barras Comida 100 y Transporte 30; línea de 115 (día 1)
# a 15 (día 2)
# --------------------------------------------------
def mostrar_analisis():
    gastos_por_categoria = {}
    gastos_por_fecha = {}

    for t in st.session_state.transacciones:
        if t["tipo"] == "Gasto":
            categoria = t["categoria"]
            fecha = t["fecha"]
            gastos_por_categoria[categoria] = gastos_por_categoria.get(categoria, 0) + t["monto"]
            gastos_por_fecha[fecha] = gastos_por_fecha.get(fecha, 0) + t["monto"]

    if not gastos_por_categoria:
        st.info("Aún no hay gastos. Registra el primero para ver tu análisis")
        return

    st.subheader("Gastos por categoría")
    df_categorias = pd.DataFrame({"Categoría": list(gastos_por_categoria.keys()),
                                  "Total": list(gastos_por_categoria.values())})
    st.bar_chart(df_categorias, x="Categoría", y="Total")

    st.subheader("Gastos por fecha")
    df_fechas = pd.DataFrame({"Fecha": list(gastos_por_fecha.keys()),
                              "Total": list(gastos_por_fecha.values())})
    st.line_chart(df_fechas, x="Fecha", y="Total")


# --------------------------------------------------
# Mostrar la presentación de la aplicación
# st.title() muestra el título, st.write() un texto
# normal y st.caption() un texto pequeño; se ve:
# Tracker de Finanzas Personales
# Lleva el control de tus gastos e ingresos de manera
# sencilla y efectiva.
# Versión 1.0
# --------------------------------------------------
st.title("Tracker de Finanzas Personales")
st.write("Lleva el control de tus gastos e ingresos de manera sencilla y efectiva.")
st.caption("Versión 1.0")

# --------------------------------------------------
# Preparar la memoria
# Se llama primero, porque las otras funciones usan la
# lista transacciones
# --------------------------------------------------
inicializar_estado()

# --------------------------------------------------
# Mostrar el formulario en la barra lateral
# st.sidebar es el panel izquierdo de la página; with
# coloca ahí todo lo que muestra la función: los campos,
# el botón y el aviso de éxito. Va antes de las pestañas
# para que la operación recién enviada ya aparezca en
# la tabla
# --------------------------------------------------
with st.sidebar:
    mostrar_formulario()

# --------------------------------------------------
# Crear las pestañas del área principal
# st.tabs() recibe una lista con los nombres y devuelve
# una pestaña por cada uno, en el mismo orden; por eso
# se guardan en tres variables en una sola línea.
# Al abrir la página se ve la primera: Resumen
# --------------------------------------------------
pestaña_resumen, pestaña_movimientos, pestaña_análisis = st.tabs(["Resumen", "Movimientos", "Análisis"])

# --------------------------------------------------
# Llenar cada pestaña
# with indica en qué pestaña se coloca el contenido.
# Resumen: muestra las cuatro métricas
# Movimientos: muestra las operaciones acumuladas
# Análisis: muestra los gráficos de gastos por categoría
# y por fecha
# --------------------------------------------------
with pestaña_resumen:
    mostrar_resumen()

with pestaña_movimientos:
    mostrar_transacciones()

with pestaña_análisis:
    mostrar_analisis()
