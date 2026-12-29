import streamlit as st

st.title("Tracker de Finanzas Personales")
st.write("Lleva el control de tus gastos e ingresos de manera sencilla y efectiva.")
st.caption("Versión 1.0")

categorías = ["Comida", "Transporte", "Entretenimiento", "Salud", "Educación", "Hogar", "Otros"]

description = st.text_input("Descripción del gasto/ingreso:", placeholder="Escribe la descripción de la operación")
# st.write("Escribirste: ", description)

monto = st.number_input("Monto:", min_value=0.0, step=1.0, format="%.2f")

fecha = st.date_input("Fecha de la operación:")

categoria = st.selectbox("Categoría:", categorías)

tipo = st.radio("Tipo", ["Gasto", "Ingreso"], horizontal=True)

st.write("Resumen de la operación:")
st.write(f"{tipo}, de ${monto} en {categoria} - {description} ({fecha})")

if "contador" not in st.session_state:
    st.session_state.contador = 0


if st.button("Incrementar"):
    st.session_state.contador +=1
    st.write("Contador: ",st.session_state.contador)



