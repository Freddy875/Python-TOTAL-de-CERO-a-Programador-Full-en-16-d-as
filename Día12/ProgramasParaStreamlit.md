# Programas que pueden tener interfaz con Streamlit

Lista de los programas de este repositorio que se pueden convertir en una aplicación web con Streamlit (`st`), ordenados del más recomendable al menos urgente dentro de cada nivel. Los programas originales no se modificaron.

**Qué cambia en todos:** `input()` se reemplaza por un campo de la página, `print()` por `st.write()`, y los datos que deben conservarse entre un clic y otro se guardan en `st.session_state`. Los menús con `while` desaparecen: los botones y las pestañas hacen ese trabajo.

---

## Nivel 1: fáciles (piden datos y muestran un resultado)

### 1. Calculadora de comisiones: `Día2/Proyecto2.py`

- **Qué hace:** pide el nombre y las ventas del mes, y calcula una comisión del 13 %.
- **Interfaz:** `st.text_input` para el nombre, `st.number_input` para las ventas y `st.metric` para la comisión.
- **Cuidado con:** nada especial; es el mejor para empezar.

### 2. Analizador de texto: `Día3/Proyecto3.py`

- **Qué hace:** cuenta tres letras y las palabras de un texto, muestra la primera y la última letra, invierte el orden de las palabras y busca "Python".
- **Interfaz:** `st.text_area` para el texto, tres `st.text_input` con `max_chars=1` y `st.metric` para los conteos.
- **Cuidado con:** el texto vacío, porque no tiene primera ni última letra.

### 3. Nombre para una marca de cerveza: `Día1/Proyecto1.py` y `Día1/Cerveceria.py`

- **Qué hace:** combina dos respuestas para formar el nombre de la marca.
- **Interfaz:** dos `st.text_input`, `st.button` y `st.success` para el nombre.
- **Cuidado con:** nada especial.

---

## Nivel 2: intermedios (necesitan recordar datos)

### 4. Control de gastos del mes: `Día8/GastosRich.py`

- **Qué hace:** registra gastos por categoría y muestra cuánto queda del presupuesto.
- **Interfaz:** `st.form` para el gasto, `st.dataframe` para la tabla, `st.progress` para el avance y `st.bar_chart` para las categorías.
- **Cuidado con:** guardar el objeto `Presupuesto` en `st.session_state`. Es el más parecido al proyecto final, y sus cálculos sirven para completarlo.

### 5. Inventario de tienda: `Día8/InventarioColorama.py`

- **Qué hace:** muestra los productos, y permite vender y surtir piezas.
- **Interfaz:** `st.dataframe` para el inventario, `st.selectbox` para el producto, `st.number_input` para la cantidad, y `st.error`, `st.warning` y `st.success` para los estados.
- **Cuidado con:** los colores de Colorama solo funcionan en la terminal.

### 6. Cuenta bancaria: `Día7/Proyecto7.py`

- **Qué hace:** permite depositar y retirar dinero, y registra al cliente en un archivo.
- **Interfaz:** `st.form` para los datos del cliente, `st.metric` para el balance y dos botones para depositar y retirar.
- **Cuidado con:** guardar la instancia de `Cliente` en `st.session_state`, o el balance vuelve a 0 en cada clic.

### 7. Turnero de farmacia: `Día8/Proyecto8.py` y `Día8/numeros.py`

- **Qué hace:** entrega un número de turno para Perfumería, Farmacia o Cosmética.
- **Interfaz:** un `st.button` por área y `st.metric` para el turno.
- **Cuidado con:** el decorador usa `print()`, que escribe en la terminal; debe devolver el texto para mostrarlo en la página.

### 8. Adivina el número: `Día4/Proyecto4.py`

- **Qué hace:** da 8 intentos para adivinar un número secreto.
- **Interfaz:** `st.number_input` para el intento, `st.button` para probar, `st.info` para las pistas y `st.balloons` al ganar.
- **Cuidado con:** guardar el número secreto y los intentos en `st.session_state`, o el número cambia en cada clic.

### 9. Ahorcado: `Día5/Proyecto5.py`

- **Qué hace:** da 6 vidas para descubrir una palabra letra por letra.
- **Interfaz:** `st.text_input` con `max_chars=1` para la letra, `st.header` para la palabra y `st.progress` para las vidas.
- **Cuidado con:** guardar la palabra, las letras y las vidas en `st.session_state`.

---

## Nivel 3: avanzados (usan archivos o internet)

### 10. Administrador de recetas: `Día6/Proyecto6.py`

- **Qué hace:** lee, crea y elimina recetas y categorías guardadas en carpetas.
- **Interfaz:** `st.sidebar` con las categorías, `st.selectbox` para la receta, `st.text_area` para escribirla y `st.checkbox` para confirmar antes de eliminar.
- **Cuidado con:** la ruta `Recetas` es relativa; solo funciona si se ejecuta desde la carpeta Día6.

### 11. Libros mejor calificados: `Día11/Proyecto11.py`

- **Qué hace:** busca los libros de 4 y 5 estrellas en 50 páginas y descarga una portada.
- **Interfaz:** `st.selectbox` para el libro, `st.image` para la portada y `st.download_button` para guardarla.
- **Cuidado con:** poner la búsqueda en una función con `@st.cache_data`, para no recorrer las 50 páginas en cada clic.

### 12. Imágenes de la NASA: `Día11/DescargarImagenNasa.py`

- **Qué hace:** muestra las últimas imágenes astronómicas y descarga la elegida.
- **Interfaz:** `st.selectbox` para el título, `st.image` para verla y `st.download_button` para guardarla.
- **Cuidado con:** usar `@st.cache_data` en la petición al sitio.

### 13. Buscador de números de serie: `Día9/Proyecto9.py`

- **Qué hace:** recorre carpetas y encuentra los números de serie con una expresión regular.
- **Interfaz:** `st.button` para buscar, `st.dataframe` para los hallazgos y `st.metric` para la cantidad y la duración.
- **Cuidado con:** cambiar `exit()` por `st.stop()`.

---

## Los que no conviene convertir

- **Juego Fantastic Fables (`Día10/main.py`):** Pygame dibuja en su propia ventana y necesita responder al teclado en tiempo real.
- **Programas de `PyQT/`:** ya tienen su propia interfaz de escritorio.
- **Prácticas cortas de cada día:** sirven para aprender un tema concreto; una interfaz no les aporta mucho.
