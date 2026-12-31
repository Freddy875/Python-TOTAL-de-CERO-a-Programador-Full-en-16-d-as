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
# Se llama primero, porque las otras dos funciones usan
# la lista transacciones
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
# Resumen y Análisis: st.info() muestra un aviso en
# azul; se ve: Próximamente
# Movimientos: muestra las operaciones acumuladas
# --------------------------------------------------
with pestaña_resumen:
    st.info("Próximamente")

with pestaña_movimientos:
    mostrar_transacciones()

with pestaña_análisis:
    st.info("Próximamente")
