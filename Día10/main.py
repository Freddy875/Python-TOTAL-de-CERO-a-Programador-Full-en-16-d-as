# ==================================================
# Día 10 - Primer juego con Pygame: Fantastic Fables
# Objetivo: Crear la ventana base del juego, dibujar
# a Alice y moverla con las flechas del teclado,
# mientras un enemigo (la zanahoria) aparece en un
# lugar aleatorio y la persigue.
# Requerimiento: La ventana debe medir 800 x 600,
# llamarse "Fantastic Fables", mostrar el logo como
# icono, tener una imagen de fondo y cerrarse solo
# cuando el usuario presiona la X. La zanahoria debe
# ir más lenta que Alice para que no la alcance de
# inmediato.
# Las imágenes deben estar en la carpeta assets,
# junto a este script:
#   assets/Logo.png   -> icono de la ventana (fondo transparente)
#   assets/Fondo.jpeg -> imagen de fondo
#   assets/Alice.png  -> personaje (fondo transparente)
#   assets/Carrot.png -> enemigo (fondo transparente)
# Antes de ejecutarlo hay que instalar pygame:
#   pip install pygame
# ==================================================

# --------------------------------------------------
# Importación de módulos
# os     -> construir la ruta a la carpeta assets sin
#           importar desde dónde se ejecute el script.
# pygame -> crea la ventana, lee los eventos y
#           dibuja en pantalla.
# random -> elegir la posición aleatoria donde
#           aparece la zanahoria.
# --------------------------------------------------
import os
import pygame
import random

# --------------------------------------------------
# Datos fijos
# carpeta_actual: carpeta donde está este script
# (Día10). Se usa __file__ para que las imágenes se
# encuentren aunque el programa se ejecute desde
# otra carpeta.
# carpeta_assets: la carpeta assets dentro de Día10.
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
# Personaje: Alice (imagen y tamaño)
# Se usa Alice.png (no Alice.jpeg) porque el formato
# JPEG no guarda transparencia: su "fondo" es un
# cuadriculado blanco. El PNG tiene el fondo
# transparente y ya viene recortado al tamaño exacto
# del personaje.
# .convert_alpha() prepara la imagen respetando la
# transparencia y hace que se dibuje más rápido.
# Para no deformarla se calcula el ancho a partir
# del alto, conservando la proporción original:
#   ancho = ancho_original * ALTO_ALICE / alto_original
# ALTO_ALICE = 150 px (un cuarto de la ventana) deja
# espacio libre para moverse.
# --------------------------------------------------
character_alice = pygame.image.load(os.path.join(carpeta_assets, "Alice.png")).convert_alpha()
ALTO_ALICE = 150
ANCHO_ALICE = round(character_alice.get_width() * ALTO_ALICE / character_alice.get_height())
character_alice = pygame.transform.smoothscale(character_alice, (ANCHO_ALICE, ALTO_ALICE))

# --------------------------------------------------
# Alice: posición inicial
# Esquina inferior izquierda, con un margen de 20 px
# a la izquierda y abajo para que se vea completa y
# no quede pegada al borde.
# - character_alice_x -> 20 px desde la izquierda
# - character_alice_y -> alto de la ventana menos el
#   alto de Alice menos el margen
# --------------------------------------------------
character_alice_x = 20
character_alice_y = ALTO - ALTO_ALICE - 20

# --------------------------------------------------
# Alice: dirección y velocidad
# character_alice_cambio_x / _y guardan hacia dónde
# se mueve en cada vuelta del loop:
# - -1 -> izquierda (x) o arriba (y)
# -  0 -> quieta
# -  1 -> derecha (x) o abajo (y)
# Empiezan en 0 porque Alice arranca sin moverse.
# speed_character_alice: píxeles que avanza por
# vuelta. La dirección se multiplica por la
# velocidad, así se cambia la rapidez en un solo
# lugar.
# --------------------------------------------------
character_alice_cambio_x = 0
character_alice_cambio_y = 0
speed_character_alice = 1

# --------------------------------------------------
# Enemigo: la zanahoria (imagen y tamaño)
# Igual que con Alice, se usa Carrot.png (no
# Carrot.jpeg) porque tiene el fondo transparente y
# viene recortada al tamaño exacto del dibujo; así
# se ve el fondo del juego alrededor de ella.
# La imagen es alargada (unas 2.3 veces más ancha
# que alta). En vez de forzarla a un cuadrado de
# 50 x 50, que la aplastaba, se escala por el alto
# conservando la proporción y queda como un
# rectángulo horizontal donde se aprecia su anchura:
#   ancho = ancho_original * ALTO_CARROT / alto_original
# ALTO_CARROT = 60 px -> queda de unos 140 x 60.
# --------------------------------------------------
carrot_img = pygame.image.load(os.path.join(carpeta_assets, "Carrot.png")).convert_alpha()
ALTO_CARROT = 60
ANCHO_CARROT = round(carrot_img.get_width() * ALTO_CARROT / carrot_img.get_height())
carrot_img = pygame.transform.smoothscale(carrot_img, (ANCHO_CARROT, ALTO_CARROT))

# --------------------------------------------------
# Zanahoria: posición inicial aleatoria y velocidad
# random.randint(inicio, fin) devuelve un número
# entero al azar entre inicio y fin (ambos
# incluidos).
# - 0 -> borde izquierdo / superior
# - ANCHO - ANCHO_CARROT -> lo más a la derecha que
#   puede aparecer sin salirse de la ventana
# - ALTO - ALTO_CARROT -> lo más abajo que puede
#   aparecer sin salirse de la ventana
# Así cada partida empieza en un lugar distinto.
# speed_carrot = 0.5 -> la mitad de la velocidad de
# Alice, para que no la alcance inmediatamente y
# haya tiempo de escapar.
# --------------------------------------------------
carrot_x = random.randint(0, ANCHO - ANCHO_CARROT)
carrot_y = random.randint(0, ALTO - ALTO_CARROT)
speed_carrot = 0.5


# --------------------------------------------------
# Funciones para dibujar
# pantalla.blit(imagen, (x, y)) pega una imagen
# sobre la pantalla en esa posición (la esquina
# superior izquierda de la imagen queda en x, y).
# character(x, y) -> dibuja a Alice.
# carrot(x, y)    -> dibuja la zanahoria.
# - x -> posición horizontal en píxeles
# - y -> posición vertical en píxeles
# --------------------------------------------------
def character(x, y):
    pantalla.blit(character_alice, (x, y))

def carrot(x, y):
    pantalla.blit(carrot_img, (x, y))

# --------------------------------------------------
# Loop de juego
# se_ejecuta: controla si el juego sigue abierto.
# Mientras sea True, el while se repite una y otra
# vez; cada vuelta es un "cuadro" del juego.
# --------------------------------------------------
se_ejecuta = True

while se_ejecuta:
    # ----------------------------------------------
    # 1. Revisar los eventos
    # pygame.event.get() devuelve todo lo que hizo el
    # usuario desde la vuelta anterior (teclas,
    # mouse, clic en la X).
    # QUIT -> clic en la X: se_ejecuta pasa a False
    #         y el loop termina.
    # ----------------------------------------------
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        # ------------------------------------------
        # 2. Presionar una flecha (KEYDOWN)
        # Al bajar una tecla se guarda la dirección:
        # - K_LEFT  -> cambio_x = -1 (izquierda)
        # - K_RIGHT -> cambio_x =  1 (derecha)
        # - K_UP    -> cambio_y = -1 (arriba; en
        #   pygame la y crece hacia abajo)
        # - K_DOWN  -> cambio_y =  1 (abajo)
        # ------------------------------------------
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_LEFT:
                character_alice_cambio_x = -1
            elif evento.key == pygame.K_RIGHT:
                character_alice_cambio_x = 1
            elif evento.key == pygame.K_UP:
                character_alice_cambio_y = -1
            elif evento.key == pygame.K_DOWN:
                character_alice_cambio_y = 1

        # ------------------------------------------
        # 3. Soltar una flecha (KEYUP)
        # Al levantar la tecla la dirección vuelve a 0
        # y Alice se detiene en ese eje. Gracias a
        # esto, mantener la tecla presionada la mueve
        # sin parar.
        # ------------------------------------------
        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                character_alice_cambio_x = 0
            elif evento.key == pygame.K_UP or evento.key == pygame.K_DOWN:
                character_alice_cambio_y = 0

    # ----------------------------------------------
    # 4. Mover a Alice
    # Nueva posición = posición + dirección * velocidad
    # ----------------------------------------------
    character_alice_x += character_alice_cambio_x * speed_character_alice
    character_alice_y += character_alice_cambio_y * speed_character_alice

    # ----------------------------------------------
    # 5. No dejar que Alice salga de la ventana
    # Si pasa del borde se regresa al límite:
    # - x mínimo: 0 / x máximo: ANCHO - ANCHO_ALICE
    # - y mínimo: 0 / y máximo: ALTO - ALTO_ALICE
    # Se resta su tamaño porque x, y marcan la
    # esquina superior izquierda de la imagen.
    # ----------------------------------------------
    if character_alice_x < 0:
        character_alice_x = 0
    elif character_alice_x > ANCHO - ANCHO_ALICE:
        character_alice_x = ANCHO - ANCHO_ALICE
    if character_alice_y < 0:
        character_alice_y = 0
    elif character_alice_y > ALTO - ALTO_ALICE:
        character_alice_y = ALTO - ALTO_ALICE

    # ----------------------------------------------
    # 6. La zanahoria persigue a Alice
    # dx, dy: cuánto le falta a la zanahoria para
    # llegar a Alice en horizontal y en vertical.
    # distancia: la línea recta entre las dos
    # (teorema de Pitágoras):
    #   distancia = raíz(dx² + dy²)  -> ** 0.5
    # dx / distancia y dy / distancia dan la
    # dirección hacia Alice con tamaño 1. Al
    # multiplicarla por speed_carrot, la zanahoria
    # avanza siempre 0.5 px por vuelta, aunque vaya
    # en diagonal.
    # Si distancia es 0 ya están en el mismo punto y
    # no se divide (dividir entre 0 da error).
    # ----------------------------------------------
    dx = character_alice_x - carrot_x
    dy = character_alice_y - carrot_y
    distancia = (dx ** 2 + dy ** 2) ** 0.5
    if distancia != 0:
        carrot_x += (dx / distancia) * speed_carrot
        carrot_y += (dy / distancia) * speed_carrot

    # ----------------------------------------------
    # 7. Dibujar el cuadro
    # El orden importa: lo que se dibuja después
    # queda encima.
    # - fondo, en (fondo_x, 0) -> centrado
    # - Alice en su posición actual
    # - la zanahoria en su posición actual
    # pygame.display.update() muestra en la ventana
    # todo lo dibujado en esta vuelta.
    # ----------------------------------------------
    pantalla.blit(fondo, (fondo_x, 0))
    character(character_alice_x, character_alice_y)
    carrot(carrot_x, carrot_y)

    pygame.display.update()

# --------------------------------------------------
# Cerrar Pygame
# Al salir del loop se cierran los módulos de pygame
# y la ventana. Lleva paréntesis () para que la
# función realmente se ejecute.
# --------------------------------------------------
pygame.quit()
