# ==================================================
# Día 10 - Primer juego con Pygame: Fantastic Fables
# Objetivo: Crear la ventana base del juego y
# mantenerla abierta con un loop que escucha los
# eventos del usuario.
# Requerimiento: La ventana debe medir 800 x 600,
# llamarse "Fantastic Fables", mostrar el logo como
# icono, tener una imagen de fondo y cerrarse solo
# cuando el usuario presiona la X.
# Las imágenes deben estar en la carpeta assets,
# junto a este script:
#   assets/Logo.png   -> icono de la ventana (fondo transparente)
#   assets/Fondo.jpeg -> imagen de fondo
#   assets/Alice.png  -> personaje (fondo transparente)
# Antes de ejecutarlo hay que instalar pygame:
#   pip install pygame
# ==================================================

# --------------------------------------------------
# Importación de módulos
# os     -> construir la ruta a la carpeta assets sin
#           importar desde dónde se ejecute el script.
# pygame -> crea la ventana, lee los eventos y
#           dibuja en pantalla.
# --------------------------------------------------
import os
import pygame

# --------------------------------------------------
# Datos fijos
# carpeta_assets: carpeta assets ubicada junto a este
# script (Día10). Se usa __file__ para que las
# imágenes se encuentren aunque el programa se
# ejecute desde otra carpeta.
# ANCHO, ALTO: tamaño de la ventana en píxeles.
# --------------------------------------------------
carpeta_actual = os.path.dirname(os.path.abspath(__file__))
carpeta_assets = os.path.join(carpeta_actual, "assets")
ANCHO = 800
ALTO = 600

# --------------------------------------------------
# Inicializar Pygame
# pygame.init() prepara todos los módulos internos
# de pygame (video, sonido, fuentes, etc.). Debe
# llamarse antes de usar cualquier otra función.
# --------------------------------------------------
pygame.init()

# --------------------------------------------------
# Crear la pantalla
# pygame.display.set_mode((ancho, alto)) abre la
# ventana y devuelve la superficie donde se dibuja.
# - ANCHO -> ancho en píxeles (800)
# - ALTO  -> alto en píxeles (600)
# --------------------------------------------------
pantalla = pygame.display.set_mode((ANCHO, ALTO))

# --------------------------------------------------
# Título e icono de la ventana
# pygame.display.set_caption(texto) cambia el título
# que aparece en la barra de la ventana.
# - "Fantastic Fables" -> nombre del juego
# pygame.image.load(ruta) carga una imagen y la
# devuelve como superficie.
# - ruta -> ubicación del archivo Logo.png (se usa
#   el PNG para que el icono no tenga fondo blanco)
# pygame.display.set_icon(imagen) pone esa imagen
# como icono de la ventana.
# - icono -> la superficie con el logo
# --------------------------------------------------
pygame.display.set_caption("Fantastic Fables")
icono = pygame.image.load(os.path.join(carpeta_assets, "Logo.png"))
pygame.display.set_icon(icono)

# --------------------------------------------------
# Fondo de la pantalla
# pygame.image.load(ruta) carga la imagen de fondo.
# - ruta -> ubicación del archivo Fondo.jpeg
# La imagen mide 1600 x 900 (formato 16:9) y la
# ventana 800 x 600 (formato 4:3). Si se estirara a
# 800 x 600 los personajes se verían aplastados, así
# que se escala por el alto conservando la
# proporción (queda de 1067 x 600) y se centra: lo
# que sobra a los lados queda fuera de la ventana.
#   ancho = ancho_original * ALTO / alto_original
#   fondo_x = (ANCHO - ancho) // 2  -> número negativo
# pygame.transform.smoothscale(imagen, (ancho, alto))
# cambia el tamaño suavizando los bordes.
# --------------------------------------------------
fondo = pygame.image.load(os.path.join(carpeta_assets, "Fondo.jpeg"))
ANCHO_FONDO = round(fondo.get_width() * ALTO / fondo.get_height())
fondo = pygame.transform.smoothscale(fondo, (ANCHO_FONDO, ALTO))
fondo_x = (ANCHO - ANCHO_FONDO) // 2

# --------------------------------------------------
# Personaje: Alice
# Se usa Alice.png (no Alice.jpeg) porque el formato
# JPEG no guarda transparencia: su "fondo" es un
# cuadriculado blanco. El PNG tiene el fondo transparente y ya viene
# recortado al tamaño exacto del personaje.
# .convert_alpha() prepara la imagen respetando la
# transparencia y hace que se dibuje más rápido.
# Para no deformarlo se calcula el ancho a partir
# del alto, conservando la proporción original:
#   ancho = ancho_original * ALTO_ALICE / alto_original
# ALTO_ALICE = 150 px (un cuarto de la
# ventana) deja espacio libre para moverse.
# Posición inicial: esquina inferior izquierda, con
# un margen de 20 px a la izquierda y abajo para que
# se vea completo y no quede pegado al borde.
# --------------------------------------------------
personaje_alice = pygame.image.load(os.path.join(carpeta_assets, "Alice.png")).convert_alpha()
ALTO_ALICE = 150
ANCHO_ALICE = round(personaje_alice.get_width() * ALTO_ALICE / personaje_alice.get_height())
personaje_alice = pygame.transform.smoothscale(personaje_alice, (ANCHO_ALICE, ALTO_ALICE))
personaje_alice_x = 20
personaje_alice_y = ALTO - ALTO_ALICE - 20

def personaje(x, y):
    pantalla.blit(personaje_alice, (x, y))

# --------------------------------------------------
# Loop de juego
# se_ejecuta: controla si el juego sigue abierto.
# En cada vuelta del while:
# 1. Revisa todos los eventos (teclas, mouse, X).
# 2. Si el evento es QUIT (clic en la X), cambia
#    se_ejecuta a False para salir del loop.
# 3. Dibuja el fondo con pantalla.blit(imagen, pos).
#    - fondo  -> la imagen a dibujar
#    - (fondo_x, 0) -> centrado horizontalmente
# 4. Actualiza la ventana para mostrar los cambios.
# --------------------------------------------------
se_ejecuta = True

while se_ejecuta:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False
    pantalla.blit(fondo, (fondo_x, 0))
    personaje(personaje_alice_x, personaje_alice_y)
    pygame.display.update()

# --------------------------------------------------
# Cerrar Pygame
# Al salir del loop se cierran los módulos de pygame
# y la ventana. Lleva paréntesis () para que la
# función realmente se ejecute.
# --------------------------------------------------
pygame.quit()
