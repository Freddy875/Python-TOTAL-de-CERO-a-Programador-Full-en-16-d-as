# ==================================================
# Día 10 - Primer juego con Pygame: Fire and Ice
# Objetivo: Crear la ventana base del juego y
# mantenerla abierta con un loop que escucha los
# eventos del usuario.
# Requerimiento: La ventana debe medir 800 x 600,
# llamarse "Fire and Ice", mostrar el logo como
# icono, tener una imagen de fondo y cerrarse solo
# cuando el usuario presiona la X.
# Las imágenes deben estar en la carpeta assets,
# junto a este script:
#   assets/Logo.jpeg  -> icono de la ventana
#   assets/Fondo.jpeg -> imagen de fondo
#   assets/Lark.png   -> personaje (fondo transparente)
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
# - "Fire and Ice" -> nombre del juego
# pygame.image.load(ruta) carga una imagen y la
# devuelve como superficie.
# - ruta -> ubicación del archivo Logo.jpeg
# pygame.display.set_icon(imagen) pone esa imagen
# como icono de la ventana.
# - icono -> la superficie con el logo
# --------------------------------------------------
pygame.display.set_caption("Fire and Ice")
icono = pygame.image.load(os.path.join(carpeta_assets, "Logo.jpeg"))
pygame.display.set_icon(icono)

# --------------------------------------------------
# Fondo de la pantalla
# pygame.image.load(ruta) carga la imagen de fondo.
# - ruta -> ubicación del archivo Fondo.jpeg
# pygame.transform.scale(imagen, (ancho, alto))
# ajusta la imagen al tamaño de la ventana.
# - fondo         -> la imagen original
# - (ANCHO, ALTO) -> nuevo tamaño: 800 x 600
# --------------------------------------------------
fondo = pygame.image.load(os.path.join(carpeta_assets, "Fondo.jpeg"))
fondo = pygame.transform.scale(fondo, (ANCHO, ALTO))

# --------------------------------------------------
# Personaje: Lark
# Se usa Lark.png (no Lark.jpeg) porque el formato
# JPEG no guarda transparencia: su "fondo" es negro.
# El PNG tiene el fondo transparente y ya viene
# recortado al tamaño exacto del personaje.
# .convert_alpha() prepara la imagen respetando la
# transparencia y hace que se dibuje más rápido.
# Para no deformarlo se calcula el ancho a partir
# del alto, conservando la proporción original:
#   ancho = ancho_original * ALTO_LARK / alto_original
# ALTO_LARK = 120 px (una quinta parte de la
# ventana) deja espacio libre para moverse.
# Posición inicial: esquina inferior izquierda, con
# un margen de 20 px a la izquierda y abajo para que
# se vea completo y no quede pegado al borde.
# --------------------------------------------------
personaje_lark = pygame.image.load(os.path.join(carpeta_assets, "Lark.png")).convert_alpha()
ALTO_LARK = 120
ANCHO_LARK = round(personaje_lark.get_width() * ALTO_LARK / personaje_lark.get_height())
personaje_lark = pygame.transform.smoothscale(personaje_lark, (ANCHO_LARK, ALTO_LARK))
personaje_lark_x = 20
personaje_lark_y = ALTO - ALTO_LARK - 20

def personaje(x, y):
    pantalla.blit(personaje_lark, (x, y))

# --------------------------------------------------
# Loop de juego
# se_ejecuta: controla si el juego sigue abierto.
# En cada vuelta del while:
# 1. Revisa todos los eventos (teclas, mouse, X).
# 2. Si el evento es QUIT (clic en la X), cambia
#    se_ejecuta a False para salir del loop.
# 3. Dibuja el fondo con pantalla.blit(imagen, pos).
#    - fondo  -> la imagen a dibujar
#    - (0, 0) -> esquina superior izquierda
# 4. Actualiza la ventana para mostrar los cambios.
# --------------------------------------------------
se_ejecuta = True

while se_ejecuta:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False
    pantalla.blit(fondo, (0, 0))
    personaje(personaje_lark_x, personaje_lark_y)
    pygame.display.update()

# --------------------------------------------------
# Cerrar Pygame
# Al salir del loop se cierran los módulos de pygame
# y la ventana. Lleva paréntesis () para que la
# función realmente se ejecute.
# --------------------------------------------------
pygame.quit()
