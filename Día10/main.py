# ==================================================
# DÍA 10 - PRIMER JUEGO CON PYGAME: FANTASTIC FABLES
# Objetivo: Crear la ventana base del juego, dibujar
# a Alice y moverla con las flechas del teclado,
# mientras un enemigo (la zanahoria) aparece en un
# lugar aleatorio y la persigue. Con Enter o la
# barra espaciadora, Alice lanza un bullet hacia el
# enemigo más cercano.
# Requerimiento: La ventana debe medir 800 x 600,
# llamarse "Fantastic Fables", mostrar el logo como
# icono, tener una imagen de fondo y cerrarse solo
# cuando el usuario presiona la X. La zanahoria debe
# ir más lenta que Alice para que no la alcance de
# inmediato. El bullet viaja en línea recta a
# velocidad constante y desaparece al golpear a
# cualquier enemigo.
# Antes de ejecutarlo hay que instalar pygame:
#   pip install pygame
# ==================================================

# --------------------------------------------------
# ASSETS
# Las imágenes deben estar en la carpeta assets,
# junto a este script:
#   assets/Logo.png   -> icono de la ventana (fondo transparente)
#   assets/Fondo.jpeg -> imagen de fondo
#   assets/Alice.png  -> personaje (fondo transparente)
#   assets/Carrot.png -> enemigo (fondo transparente)
#   assets/Bullet.png -> bala que lanza Alice (fondo transparente)
# --------------------------------------------------


# --------------------------------------------------
# IMPORTACIÓN DE MÓDULOS
# --------------------------------------------------

# --------------------------------------------------
# os -> construir la ruta a la carpeta assets sin
#       importar desde dónde se ejecute el script.
# --------------------------------------------------
import os

# --------------------------------------------------
# pygame -> crea la ventana, lee los eventos y
#           dibuja en pantalla.
# --------------------------------------------------
import pygame

# --------------------------------------------------
# random -> elegir la posición aleatoria donde
#           aparece la zanahoria.
# --------------------------------------------------
import random

# --------------------------------------------------
# math -> calcular el ángulo para girar el bullet
#         y que apunte hacia el enemigo.
# --------------------------------------------------
import math


# --------------------------------------------------
# DATOS FIJOS
# --------------------------------------------------

# --------------------------------------------------
# carpeta_actual -> carpeta donde está este script
# (Día10). Se usa __file__ para que las imágenes se
# encuentren aunque el programa se ejecute desde
# otra carpeta.
# --------------------------------------------------
carpeta_actual = os.path.dirname(os.path.abspath(__file__))

# --------------------------------------------------
# carpeta_assets -> la carpeta assets dentro de Día10.
# --------------------------------------------------
carpeta_assets = os.path.join(carpeta_actual, "assets")

# --------------------------------------------------
# ANCHO, ALTO -> tamaño de la ventana en píxeles.
# --------------------------------------------------
ANCHO = 800
ALTO = 600

# --------------------------------------------------
# FPS -> cuadros (vueltas del loop) por segundo.
# Sin este límite el loop corría a más de 1000
# vueltas por segundo y el bullet cruzaba la
# pantalla tan rápido que no se veía. Con 60, las
# velocidades son iguales en cualquier computadora.
# --------------------------------------------------
FPS = 60


# --------------------------------------------------
# INICIALIZAR PYGAME
# --------------------------------------------------

# --------------------------------------------------
# pygame.init() -> prepara todos los módulos internos
# de pygame (video, sonido, fuentes, etc.). Debe
# llamarse antes de usar cualquier otra función.
# --------------------------------------------------
pygame.init()


# --------------------------------------------------
# CREAR LA PANTALLA
# --------------------------------------------------

# --------------------------------------------------
# pygame.display.set_mode((ancho, alto)) -> abre la
# ventana y devuelve la superficie donde se dibuja.
# - ANCHO -> ancho en píxeles (800)
# - ALTO  -> alto en píxeles (600)
# --------------------------------------------------
pantalla = pygame.display.set_mode((ANCHO, ALTO))

# --------------------------------------------------
# pygame.time.Clock() -> un reloj que se usa al final
# de cada vuelta para esperar lo necesario y no
# pasar de FPS cuadros por segundo.
# --------------------------------------------------
reloj = pygame.time.Clock()


# --------------------------------------------------
# TÍTULO E ICONO DE LA VENTANA
# --------------------------------------------------

# --------------------------------------------------
# pygame.display.set_caption(texto) -> cambia el
# título que aparece en la barra de la ventana.
# - "Fantastic Fables" -> nombre del juego
# --------------------------------------------------
pygame.display.set_caption("Fantastic Fables")

# --------------------------------------------------
# pygame.image.load(ruta) -> carga una imagen y la
# devuelve como superficie.
# - ruta -> ubicación del archivo Logo.png (se usa
#   el PNG para que el icono no tenga fondo blanco)
# --------------------------------------------------
icono = pygame.image.load(os.path.join(carpeta_assets, "Logo.png"))

# --------------------------------------------------
# pygame.display.set_icon(imagen) -> pone esa imagen
# como icono de la ventana.
# - icono -> la superficie con el logo
# --------------------------------------------------
pygame.display.set_icon(icono)


# --------------------------------------------------
# FONDO DE LA PANTALLA
# --------------------------------------------------

# --------------------------------------------------
# pygame.image.load(ruta) -> carga la imagen de fondo.
# - ruta -> ubicación del archivo Fondo.jpeg
# --------------------------------------------------
fondo = pygame.image.load(os.path.join(carpeta_assets, "Fondo.jpeg"))

# --------------------------------------------------
# ANCHO_FONDO -> la imagen mide 1600 x 900 (16:9) y
# la ventana 800 x 600 (4:3). Si se estirara a
# 800 x 600 los personajes se verían aplastados, así
# que se escala por el alto conservando la
# proporción (queda de 1067 x 600):
#   ancho = ancho_original * ALTO / alto_original
# --------------------------------------------------
ANCHO_FONDO = round(fondo.get_width() * ALTO / fondo.get_height())

# --------------------------------------------------
# pygame.transform.smoothscale(imagen, (ancho, alto))
# -> cambia el tamaño suavizando los bordes.
# --------------------------------------------------
fondo = pygame.transform.smoothscale(fondo, (ANCHO_FONDO, ALTO))

# --------------------------------------------------
# fondo_x -> centra la imagen; da un número negativo
# y lo que sobra a los lados queda fuera de la
# ventana.
# --------------------------------------------------
fondo_x = (ANCHO - ANCHO_FONDO) // 2


# --------------------------------------------------
# PERSONAJE: ALICE (IMAGEN Y TAMAÑO)
# --------------------------------------------------

# --------------------------------------------------
# Alice.png -> se usa en vez de Alice.jpeg porque el
# JPEG no guarda transparencia (su "fondo" es un
# cuadriculado blanco). El PNG tiene el fondo
# transparente y ya viene recortado al tamaño exacto
# del personaje.
# .convert_alpha() -> prepara la imagen respetando
# la transparencia y hace que se dibuje más rápido.
# --------------------------------------------------
character_alice = pygame.image.load(os.path.join(carpeta_assets, "Alice.png")).convert_alpha()

# --------------------------------------------------
# ALTO_ALICE -> 150 px (un cuarto de la ventana),
# deja espacio libre para moverse.
# --------------------------------------------------
ALTO_ALICE = 150

# --------------------------------------------------
# ANCHO_ALICE -> se calcula a partir del alto para
# no deformarla, conservando la proporción original:
#   ancho = ancho_original * ALTO_ALICE / alto_original
# --------------------------------------------------
ANCHO_ALICE = round(character_alice.get_width() * ALTO_ALICE / character_alice.get_height())

# --------------------------------------------------
# smoothscale -> aplica el nuevo tamaño a la imagen.
# --------------------------------------------------
character_alice = pygame.transform.smoothscale(character_alice, (ANCHO_ALICE, ALTO_ALICE))


# --------------------------------------------------
# ALICE: POSICIÓN INICIAL
# --------------------------------------------------

# --------------------------------------------------
# Esquina inferior izquierda, con un margen de 20 px
# para que se vea completa y no quede pegada al borde.
# - character_alice_x -> 20 px desde la izquierda
# --------------------------------------------------
character_alice_x = 20

# --------------------------------------------------
# - character_alice_y -> alto de la ventana menos el
#   alto de Alice menos el margen
# --------------------------------------------------
character_alice_y = ALTO - ALTO_ALICE - 20


# --------------------------------------------------
# ALICE: DIRECCIÓN Y VELOCIDAD
# --------------------------------------------------

# --------------------------------------------------
# character_alice_cambio_x / _y -> hacia dónde se
# mueve en cada vuelta del loop:
# - -1 -> izquierda (x) o arriba (y)
# -  0 -> quieta
# -  1 -> derecha (x) o abajo (y)
# Empiezan en 0 porque Alice arranca sin moverse.
# --------------------------------------------------
character_alice_cambio_x = 0
character_alice_cambio_y = 0

# --------------------------------------------------
# speed_character_alice -> píxeles que avanza por
# vuelta. La dirección se multiplica por la
# velocidad, así se cambia la rapidez en un solo
# lugar. Con 60 FPS, 5 px por vuelta son 300 px
# por segundo.
# --------------------------------------------------
speed_character_alice = 5


# --------------------------------------------------
# ENEMIGO: LA ZANAHORIA (IMAGEN Y TAMAÑO)
# --------------------------------------------------

# --------------------------------------------------
# Carrot.png -> igual que con Alice, se usa el PNG
# porque tiene el fondo transparente y viene
# recortada al tamaño exacto del dibujo; así se ve
# el fondo del juego alrededor de ella.
# --------------------------------------------------
carrot_img = pygame.image.load(os.path.join(carpeta_assets, "Carrot.png")).convert_alpha()

# --------------------------------------------------
# ALTO_CARROT -> 60 px.
# --------------------------------------------------
ALTO_CARROT = 60

# --------------------------------------------------
# ANCHO_CARROT -> la imagen es alargada (unas 2.3
# veces más ancha que alta). En vez de forzarla a un
# cuadrado de 50 x 50, que la aplastaba, se escala
# por el alto conservando la proporción y queda de
# unos 140 x 60:
#   ancho = ancho_original * ALTO_CARROT / alto_original
# --------------------------------------------------
ANCHO_CARROT = round(carrot_img.get_width() * ALTO_CARROT / carrot_img.get_height())

# --------------------------------------------------
# smoothscale -> aplica el nuevo tamaño a la imagen.
# --------------------------------------------------
carrot_img = pygame.transform.smoothscale(carrot_img, (ANCHO_CARROT, ALTO_CARROT))


# --------------------------------------------------
# ZANAHORIA: POSICIÓN INICIAL Y VELOCIDAD
# --------------------------------------------------

# --------------------------------------------------
# random.randint(inicio, fin) -> número entero al
# azar entre inicio y fin (ambos incluidos). Así
# cada partida empieza en un lugar distinto.
# - 0 -> borde izquierdo / superior
# - ANCHO - ANCHO_CARROT -> lo más a la derecha que
#   puede aparecer sin salirse de la ventana
# --------------------------------------------------
carrot_x = random.randint(0, ANCHO - ANCHO_CARROT)

# --------------------------------------------------
# - ALTO - ALTO_CARROT -> lo más abajo que puede
#   aparecer sin salirse de la ventana
# --------------------------------------------------
carrot_y = random.randint(0, ALTO - ALTO_CARROT)

# --------------------------------------------------
# speed_carrot -> 2.5, la mitad de la velocidad de
# Alice, para que no la alcance inmediatamente y
# haya tiempo de escapar.
# --------------------------------------------------
speed_carrot = 2.5


# --------------------------------------------------
# BULLET (IMAGEN Y TAMAÑO)
# --------------------------------------------------

# --------------------------------------------------
# Bullet.png -> igual que con Alice y la zanahoria,
# se usa el PNG porque tiene el fondo transparente
# y viene recortado al tamaño exacto del dibujo (el
# JPEG traía un cuadriculado que se veía como un
# rectángulo alrededor del bullet).
# .convert_alpha() -> respeta la transparencia, la
# dibuja más rápido y hace que al girarla las
# esquinas que se agregan también sean
# transparentes.
# --------------------------------------------------
bullet_img = pygame.image.load(os.path.join(carpeta_assets, "Bullet.png")).convert_alpha()

# --------------------------------------------------
# ALTO_BULLET -> igual que ALTO_CARROT (60 px), para
# que el bullet sea del mismo tamaño que la
# zanahoria.
# --------------------------------------------------
ALTO_BULLET = ALTO_CARROT

# --------------------------------------------------
# ANCHO_BULLET -> se escala por el alto conservando
# la proporción; queda de unos 137 x 60, casi igual
# que la zanahoria (140 x 60):
#   ancho = ancho_original * ALTO_BULLET / alto_original
# --------------------------------------------------
ANCHO_BULLET = round(bullet_img.get_width() * ALTO_BULLET / bullet_img.get_height())

# --------------------------------------------------
# smoothscale -> aplica el nuevo tamaño a la imagen.
# --------------------------------------------------
bullet_img = pygame.transform.smoothscale(bullet_img, (ANCHO_BULLET, ALTO_BULLET))


# --------------------------------------------------
# BULLET: ESTADO, POSICIÓN Y VELOCIDAD
# --------------------------------------------------

# --------------------------------------------------
# bullet_activo -> si hay un bullet volando:
# - False -> no hay ninguno, Enter puede lanzar uno
# - True  -> va volando; Enter no hace nada hasta
#   que desaparezca
# --------------------------------------------------
bullet_activo = False

# --------------------------------------------------
# bullet_x, bullet_y -> el CENTRO del bullet (no su
# esquina). Así es más fácil lanzarlo desde el
# centro de Alice y revisar si toca a un enemigo.
# --------------------------------------------------
bullet_x = 0
bullet_y = 0

# --------------------------------------------------
# bullet_cambio_x / _y -> dirección hacia el enemigo
# con tamaño 1. Se calcula una sola vez al lanzarlo
# y ya no cambia: por eso viaja en línea recta.
# --------------------------------------------------
bullet_cambio_x = 0
bullet_cambio_y = 0

# --------------------------------------------------
# bullet_girado -> la imagen del bullet girada para
# que la punta mire hacia el enemigo.
# --------------------------------------------------
bullet_girado = bullet_img

# --------------------------------------------------
# speed_bullet -> 8 px por vuelta (480 px por
# segundo), siempre igual (velocidad constante);
# más rápido que Alice y que la zanahoria, pero lo
# bastante lento para verlo volar.
# --------------------------------------------------
speed_bullet = 8


# --------------------------------------------------
# FUNCIONES PARA DIBUJAR
# --------------------------------------------------

# --------------------------------------------------
# pantalla.blit(imagen, (x, y)) -> pega una imagen
# sobre la pantalla en esa posición (la esquina
# superior izquierda de la imagen queda en x, y).
# - x -> posición horizontal en píxeles
# - y -> posición vertical en píxeles
# --------------------------------------------------

# --------------------------------------------------
# character(x, y) -> dibuja a Alice.
# --------------------------------------------------
def character(x, y):
    pantalla.blit(character_alice, (x, y))

# --------------------------------------------------
# carrot(x, y) -> dibuja la zanahoria.
# --------------------------------------------------
def carrot(x, y):
    pantalla.blit(carrot_img, (x, y))

# --------------------------------------------------
# bullet(x, y) -> dibuja el bullet. Como x, y son su
# centro, se le resta la mitad de su tamaño para
# saber dónde va la esquina superior izquierda.
# --------------------------------------------------
def bullet(x, y):
    pantalla.blit(bullet_girado, (x - bullet_girado.get_width() / 2, y - bullet_girado.get_height() / 2))


# --------------------------------------------------
# FUNCIONES DE LOS ENEMIGOS
# --------------------------------------------------

# --------------------------------------------------
# lista_enemigos() -> devuelve todos los enemigos
# como (nombre, x, y, ancho, alto). Al agregar uno
# nuevo (por ejemplo el White Rabbit) se suma otra
# línea aquí y el bullet ya podrá apuntarle y
# golpearlo. El nombre sirve para saber a quién
# golpeó (paso 8 del loop).
# --------------------------------------------------
def lista_enemigos():
    return [
        ("carrot", carrot_x, carrot_y, ANCHO_CARROT, ALTO_CARROT),
    ]

# --------------------------------------------------
# posicion_lejos_de_alice(ancho, alto) -> elige una
# posición al azar dentro de la ventana que esté a
# más de 300 px de Alice, para que el enemigo no
# reaparezca encima de ella. Si sale muy cerca, el
# while vuelve a sortear.
# - ancho, alto -> tamaño del enemigo, para que no
#   se salga de la ventana
# --------------------------------------------------
def posicion_lejos_de_alice(ancho, alto):
    while True:
        x = random.randint(0, ANCHO - ancho)
        y = random.randint(0, ALTO - alto)
        if ((x - character_alice_x) ** 2 + (y - character_alice_y) ** 2) ** 0.5 > 300:
            return x, y

# --------------------------------------------------
# enemigo_mas_cercano(x, y) -> revisa cada enemigo y
# devuelve el centro (centro_x, centro_y) del que
# está más cerca del punto x, y. Si no hay enemigos
# devuelve None.
# - x, y -> punto desde donde se mide (Alice)
# --------------------------------------------------
def enemigo_mas_cercano(x, y):
    mas_cercano = None
    menor_distancia = 0
    for nombre, enemigo_x, enemigo_y, enemigo_ancho, enemigo_alto in lista_enemigos():
        # ------------------------------------------
        # centro del enemigo = esquina + mitad del
        # tamaño
        # ------------------------------------------
        centro_x = enemigo_x + enemigo_ancho / 2
        centro_y = enemigo_y + enemigo_alto / 2

        # ------------------------------------------
        # distancia_enemigo -> Pitágoras otra vez,
        # igual que en la persecución de la zanahoria.
        # ------------------------------------------
        distancia_enemigo = ((centro_x - x) ** 2 + (centro_y - y) ** 2) ** 0.5

        # ------------------------------------------
        # Si es el primero o está más cerca que el
        # mejor hasta ahora, se guarda.
        # ------------------------------------------
        if mas_cercano is None or distancia_enemigo < menor_distancia:
            mas_cercano = (centro_x, centro_y)
            menor_distancia = distancia_enemigo
    return mas_cercano


# --------------------------------------------------
# LOOP DE JUEGO
# --------------------------------------------------

# --------------------------------------------------
# se_ejecuta -> controla si el juego sigue abierto.
# Mientras sea True, el while se repite una y otra
# vez; cada vuelta es un "cuadro" del juego.
# --------------------------------------------------
se_ejecuta = True

while se_ejecuta:
    # ----------------------------------------------
    # 1. REVISAR LOS EVENTOS
    # ----------------------------------------------

    # ----------------------------------------------
    # pygame.event.get() -> devuelve todo lo que hizo
    # el usuario desde la vuelta anterior (teclas,
    # mouse, clic en la X).
    # ----------------------------------------------
    for evento in pygame.event.get():
        # ------------------------------------------
        # QUIT -> clic en la X: se_ejecuta pasa a
        # False y el loop termina.
        # ------------------------------------------
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        # ------------------------------------------
        # 2. PRESIONAR UNA TECLA (KEYDOWN)
        # ------------------------------------------

        # ------------------------------------------
        # KEYDOWN -> al bajar una tecla se guarda la
        # dirección.
        # ------------------------------------------
        if evento.type == pygame.KEYDOWN:
            # --------------------------------------
            # K_LEFT -> cambio_x = -1 (izquierda)
            # --------------------------------------
            if evento.key == pygame.K_LEFT:
                character_alice_cambio_x = -1
            # --------------------------------------
            # K_RIGHT -> cambio_x = 1 (derecha)
            # --------------------------------------
            elif evento.key == pygame.K_RIGHT:
                character_alice_cambio_x = 1
            # --------------------------------------
            # K_UP -> cambio_y = -1 (arriba; en pygame
            # la y crece hacia abajo)
            # --------------------------------------
            elif evento.key == pygame.K_UP:
                character_alice_cambio_y = -1
            # --------------------------------------
            # K_DOWN -> cambio_y = 1 (abajo)
            # --------------------------------------
            elif evento.key == pygame.K_DOWN:
                character_alice_cambio_y = 1
            # --------------------------------------
            # K_RETURN / K_KP_ENTER / K_SPACE -> Enter
            # del teclado, Enter del teclado numérico
            # o la barra espaciadora: lanza un bullet
            # si no hay otro volando.
            # --------------------------------------
            elif evento.key == pygame.K_RETURN or evento.key == pygame.K_KP_ENTER or evento.key == pygame.K_SPACE:
                if not bullet_activo:
                    # ------------------------------
                    # Sale del centro de Alice.
                    # ------------------------------
                    bullet_x = character_alice_x + ANCHO_ALICE / 2
                    bullet_y = character_alice_y + ALTO_ALICE / 2

                    # ------------------------------
                    # objetivo -> centro del enemigo
                    # más cercano en este momento.
                    # ------------------------------
                    objetivo = enemigo_mas_cercano(bullet_x, bullet_y)

                    if objetivo is not None:
                        # --------------------------
                        # Igual que con la zanahoria:
                        # dx, dy y Pitágoras para la
                        # dirección con tamaño 1.
                        # --------------------------
                        dx_bullet = objetivo[0] - bullet_x
                        dy_bullet = objetivo[1] - bullet_y
                        distancia_bullet = (dx_bullet ** 2 + dy_bullet ** 2) ** 0.5

                        if distancia_bullet != 0:
                            bullet_cambio_x = dx_bullet / distancia_bullet
                            bullet_cambio_y = dy_bullet / distancia_bullet

                            # ----------------------
                            # math.atan2(y, x) -> el
                            # ángulo de la dirección.
                            # Se usa -y porque en
                            # pygame la y crece hacia
                            # abajo.
                            # math.degrees -> lo pasa
                            # a grados.
                            # ----------------------
                            angulo = math.degrees(math.atan2(-bullet_cambio_y, bullet_cambio_x))

                            # ----------------------
                            # pygame.transform.rotate
                            # (imagen, grados) -> gira
                            # la imagen (la original
                            # mira a la derecha).
                            # ----------------------
                            bullet_girado = pygame.transform.rotate(bullet_img, angulo)

                            bullet_activo = True

        # ------------------------------------------
        # 3. SOLTAR UNA FLECHA (KEYUP)
        # ------------------------------------------

        # ------------------------------------------
        # KEYUP -> al levantar la tecla la dirección
        # vuelve a 0 y Alice se detiene en ese eje.
        # Gracias a esto, mantener la tecla
        # presionada la mueve sin parar.
        # ------------------------------------------
        if evento.type == pygame.KEYUP:
            # --------------------------------------
            # Izquierda o derecha -> se detiene en x
            # --------------------------------------
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                character_alice_cambio_x = 0
            # --------------------------------------
            # Arriba o abajo -> se detiene en y
            # --------------------------------------
            elif evento.key == pygame.K_UP or evento.key == pygame.K_DOWN:
                character_alice_cambio_y = 0

    # ----------------------------------------------
    # 4. MOVER A ALICE
    # ----------------------------------------------

    # ----------------------------------------------
    # Nueva posición = posición + dirección * velocidad
    # ----------------------------------------------
    character_alice_x += character_alice_cambio_x * speed_character_alice
    character_alice_y += character_alice_cambio_y * speed_character_alice

    # ----------------------------------------------
    # 5. NO DEJAR QUE ALICE SALGA DE LA VENTANA
    # ----------------------------------------------

    # ----------------------------------------------
    # Si pasa del borde se regresa al límite. Se resta
    # su tamaño porque x, y marcan la esquina superior
    # izquierda de la imagen.
    # - x mínimo: 0 / x máximo: ANCHO - ANCHO_ALICE
    # ----------------------------------------------
    if character_alice_x < 0:
        character_alice_x = 0
    elif character_alice_x > ANCHO - ANCHO_ALICE:
        character_alice_x = ANCHO - ANCHO_ALICE

    # ----------------------------------------------
    # - y mínimo: 0 / y máximo: ALTO - ALTO_ALICE
    # ----------------------------------------------
    if character_alice_y < 0:
        character_alice_y = 0
    elif character_alice_y > ALTO - ALTO_ALICE:
        character_alice_y = ALTO - ALTO_ALICE

    # ----------------------------------------------
    # 6. LA ZANAHORIA PERSIGUE A ALICE
    # ----------------------------------------------

    # ----------------------------------------------
    # dx, dy -> cuánto le falta a la zanahoria para
    # llegar a Alice en horizontal y en vertical.
    # ----------------------------------------------
    dx = character_alice_x - carrot_x
    dy = character_alice_y - carrot_y

    # ----------------------------------------------
    # distancia -> la línea recta entre las dos
    # (teorema de Pitágoras):
    #   distancia = raíz(dx² + dy²)  -> ** 0.5
    # ----------------------------------------------
    distancia = (dx ** 2 + dy ** 2) ** 0.5

    # ----------------------------------------------
    # dx / distancia y dy / distancia -> dan la
    # dirección hacia Alice con tamaño 1. Al
    # multiplicarla por speed_carrot, la zanahoria
    # avanza siempre 0.5 px por vuelta, aunque vaya
    # en diagonal.
    # Si distancia es 0 ya están en el mismo punto y
    # no se divide (dividir entre 0 da error).
    # ----------------------------------------------
    if distancia != 0:
        carrot_x += (dx / distancia) * speed_carrot
        carrot_y += (dy / distancia) * speed_carrot

    # ----------------------------------------------
    # 7. MOVER EL BULLET
    # ----------------------------------------------

    # ----------------------------------------------
    # Avanza siempre en la misma dirección y con la
    # misma velocidad -> línea recta y constante.
    # ----------------------------------------------
    if bullet_activo:
        bullet_x += bullet_cambio_x * speed_bullet
        bullet_y += bullet_cambio_y * speed_bullet

        # ------------------------------------------
        # Si el enemigo se movió y el bullet falla,
        # desaparece al salir de la ventana.
        # ------------------------------------------
        if bullet_x < 0 or bullet_x > ANCHO or bullet_y < 0 or bullet_y > ALTO:
            bullet_activo = False

    # ----------------------------------------------
    # 8. EL BULLET GOLPEA A UN ENEMIGO
    # ----------------------------------------------

    # ----------------------------------------------
    # pygame.Rect(x, y, ancho, alto) -> el rectángulo
    # que ocupa el enemigo.
    # .collidepoint(x, y) -> True si el punto está
    # dentro. Se revisa el centro del bullet contra
    # todos los enemigos, así funciona con los que
    # se agreguen después.
    # ----------------------------------------------
    if bullet_activo:
        for nombre, enemigo_x, enemigo_y, enemigo_ancho, enemigo_alto in lista_enemigos():
            if pygame.Rect(enemigo_x, enemigo_y, enemigo_ancho, enemigo_alto).collidepoint(bullet_x, bullet_y):
                # ----------------------------------
                # El bullet desaparece.
                # ----------------------------------
                bullet_activo = False

                # ----------------------------------
                # El enemigo golpeado reaparece lejos
                # de Alice. Así se nota el golpe y el
                # siguiente disparo tiene distancia
                # para verse volar. Para el White
                # Rabbit se agrega otro elif con su
                # nombre.
                # ----------------------------------
                if nombre == "carrot":
                    carrot_x, carrot_y = posicion_lejos_de_alice(ANCHO_CARROT, ALTO_CARROT)

    # ----------------------------------------------
    # 9. DIBUJAR EL CUADRO
    # ----------------------------------------------

    # ----------------------------------------------
    # El orden importa: lo que se dibuja después
    # queda encima.
    # - fondo, en (fondo_x, 0) -> centrado
    # ----------------------------------------------
    pantalla.blit(fondo, (fondo_x, 0))

    # ----------------------------------------------
    # - Alice en su posición actual
    # ----------------------------------------------
    character(character_alice_x, character_alice_y)

    # ----------------------------------------------
    # - la zanahoria en su posición actual
    # ----------------------------------------------
    carrot(carrot_x, carrot_y)

    # ----------------------------------------------
    # - el bullet, solo si está volando
    # ----------------------------------------------
    if bullet_activo:
        bullet(bullet_x, bullet_y)

    # ----------------------------------------------
    # pygame.display.update() -> muestra en la ventana
    # todo lo dibujado en esta vuelta.
    # ----------------------------------------------
    pygame.display.update()

    # ----------------------------------------------
    # reloj.tick(FPS) -> espera lo que falte para que
    # cada vuelta dure 1/60 de segundo.
    # ----------------------------------------------
    reloj.tick(FPS)


# --------------------------------------------------
# CERRAR PYGAME
# --------------------------------------------------

# --------------------------------------------------
# pygame.quit() -> al salir del loop cierra los
# módulos de pygame y la ventana. Lleva paréntesis
# () para que la función realmente se ejecute.
# --------------------------------------------------
pygame.quit()
