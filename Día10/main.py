# ==================================================
# Día 10 - Primer juego con Pygame
# Objetivo: Crear la ventana base del juego y
# mantenerla abierta con un loop que escucha los
# eventos del usuario.
# Requerimiento: La ventana debe medir 800 x 600,
# tener fondo negro y cerrarse solo cuando el
# usuario presiona la X.
# Antes de ejecutarlo hay que instalar pygame:
#   pip install pygame
# ==================================================

# --------------------------------------------------
# Importación del módulo
# pygame -> crea la ventana, lee los eventos y
# dibuja en pantalla.
# --------------------------------------------------
import pygame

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
# - 800 -> ancho en píxeles
# - 600 -> alto en píxeles
# --------------------------------------------------

pantalla = pygame.display.set_mode((800, 600))

# --------------------------------------------------
# Loop de juego
# se_ejecuta: controla si el juego sigue abierto.
# En cada vuelta del while:
# 1. Revisa todos los eventos (teclas, mouse, X).
# 2. Si el evento es QUIT (clic en la X), cambia
#    se_ejecuta a False para salir del loop.
# 3. Rellena la pantalla con negro (0, 0, 0) en RGB.
# 4. Actualiza la ventana para mostrar los cambios.
# --------------------------------------------------
se_ejecuta = True

while se_ejecuta:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False
    pantalla.fill((0, 0, 0))  # Rellenar la pantalla con negro
    pygame.display.update()

# --------------------------------------------------
# Cerrar Pygame
# Al salir del loop se cierran los módulos de pygame
# y la ventana.
# --------------------------------------------------
pygame.quit
