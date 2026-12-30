# ==================================================
# Práctica: Proyecto final - Tracker de Finanzas Personales
# Objetivo: Crear una aplicación web con Streamlit que
# permita registrar gastos e ingresos mediante un
# formulario, guardar cada operación en la memoria de
# la sesión y mostrar las operaciones acumuladas.
# ==================================================

# --------------------------------------------------
# Importar la librería Streamlit
# Permite crear aplicaciones web solo con Python;
# as st le asigna el alias st para escribir menos.
# Para abrir la aplicación en el navegador, se escribe
# en la terminal, dentro de la carpeta Día12:
# streamlit run app_proyecto_final.py
# --------------------------------------------------
import streamlit as st
import pandas as pd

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
# Crear la lista de categorías
# categorías guarda las opciones que se mostrarán en
# la lista desplegable del formulario
# --------------------------------------------------
categorías = ["Comida", "Transporte", "Entretenimiento", "Salud", "Educación", "Hogar", "Otros"]

# --------------------------------------------------
# Preparar la memoria de la sesión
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
if "transacciones" not in st.session_state:
    st.session_state.transacciones = []

# --------------------------------------------------
# Crear el formulario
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
# Mostrar las operaciones acumuladas
# for recorre la lista transacciones y almacena
# temporalmente cada operación en la variable
# transaccion; st.write() muestra su diccionario.
# Resultado esperado: por ejemplo, los datos Tacos,
# 85, la fecha elegida, Comida y Gasto
# --------------------------------------------------

st.subheader("Transacciones registradas:")

if st.session_state.trasacciones:
    df = pd.DataFrame(st.session_state.transacciones)
    st.dataframe(df)
else: 
    st.info("No hay transacciones registradas")

# st.table(df)