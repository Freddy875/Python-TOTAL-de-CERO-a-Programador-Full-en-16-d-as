# ==================================================
# Práctica: Mi primera aplicación con Streamlit
# Objetivo: Crear una aplicación web sencilla que
# muestre en el navegador distintos tipos de texto:
# título, texto normal, Markdown, encabezado,
# subtítulo y texto pequeño.
# ==================================================

# --------------------------------------------------
# Importar la librería Streamlit
# Permite crear aplicaciones web solo con Python;
# as st le asigna el alias st para escribir menos
# --------------------------------------------------
import streamlit as st

# --------------------------------------------------
# Mostrar el título de la aplicación
# st.title() muestra el texto más grande de la página;
# se ve: Mi primera aplicación con Streamlit
# --------------------------------------------------
st.title("Mi primera aplicación con Streamlit")

# --------------------------------------------------
# Escribir un texto normal
# st.write() muestra en la página el contenido que
# recibe; se ve: ¡Hola, mundo! Esta es mi primera
# aplicación web usando Streamlit.
# --------------------------------------------------
st.write("¡Hola, mundo! Esta es mi primera aplicación web usando Streamlit.")

# --------------------------------------------------
# Dar formato al texto con Markdown
# st.markdown() interpreta los símbolos de Markdown:
# ** ** muestra el texto en negrita y * * en cursiva;
# los asteriscos no aparecen en la página
# --------------------------------------------------
st.markdown("**Esto es negrita** y *esto es cursiva* usando Markdown.")

# --------------------------------------------------
# Mostrar un encabezado
# st.header() sirve para separar secciones; es más
# pequeño que st.title(); se ve: Un titulo grande
# --------------------------------------------------
st.header("Un titulo grande")

# --------------------------------------------------
# Mostrar un subtítulo
# st.subheader() es más pequeño que st.header();
# se ve: Un subtitulo
# --------------------------------------------------
st.subheader("Un subtitulo")

# --------------------------------------------------
# Mostrar un texto pequeño
# st.caption() se usa para notas o aclaraciones, con
# letra pequeña; se ve: Este texto es pequeño
# --------------------------------------------------
st.caption("Este texto es pequeño")