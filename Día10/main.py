# ==================================================
# DÍA 10 - PRIMER JUEGO CON PYGAME: FANTASTIC FABLES
# Objetivo: Crear la ventana base del juego, dibujar
# a Alice y moverla con las flechas del teclado,
# mientras varios enemigos (las zanahorias) entran
# desde los bordes de la pantalla y la persiguen.
# Con Enter o la barra espaciadora, Alice lanza un
# bullet hacia la zanahoria más cercana.
# Requerimiento: La ventana debe medir 800 x 600,
# llamarse "Fantastic Fables", mostrar el logo como
# icono, tener una imagen de fondo y cerrarse solo
# cuando el usuario presiona la X. Las zanahorias se
# guardan en una lista llamada carrots y cada una
# tiene su propia posición. Cada 5 segundos aparece
# una zanahoria nueva desde un borde al azar
# (arriba, abajo, izquierda o derecha). Las
# zanahorias van más lentas que Alice para que no la
# alcancen de inmediato. Todas las zanahorias tienen
# el mismo tamaño y todos los bullets también. Cada
# bullet viaja en línea recta a velocidad constante
# y desaparece, junto con la zanahoria, al golpearla.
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
# random -> elegir el borde y la posición al azar
#           donde aparece cada zanahoria.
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
# TIEMPO_NUEVO_CARROT -> cada cuántos milisegundos
# aparece una zanahoria nueva (5000 ms = 5 segundos).
# --------------------------------------------------
TIEMPO_NUEVO_CARROT = 5000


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
# FUNCIÓN PARA CARGAR IMÁGENES
# --------------------------------------------------

# --------------------------------------------------
# cargar_imagen(archivo, alto) -> carga un PNG de la
# carpeta assets y lo escala a ese alto conservando
# la proporción, para no deformarlo:
#   ancho = ancho_original * alto / alto_original
# Devuelve la imagen ya escalada.
# - archivo -> nombre del PNG (por ejemplo "Alice.png")
# - alto    -> alto final en píxeles
# .convert_alpha() -> respeta la transparencia, la
# dibuja más rápido y hace que al girarla las
# esquinas que se agregan también sean
# transparentes.
# pygame.transform.smoothscale(imagen, (ancho, alto))
# -> cambia el tamaño suavizando los bordes.
# --------------------------------------------------
def cargar_imagen(archivo, alto):
    imagen = pygame.image.load(os.path.join(carpeta_assets, archivo)).convert_alpha()
    ancho = round(imagen.get_width() * alto / imagen.get_height())
    return pygame.transform.smoothscale(imagen, (ancho, alto))


# --------------------------------------------------
# FONDO DE LA PANTALLA
# --------------------------------------------------

# --------------------------------------------------
# pygame.image.load(ruta) -> carga la imagen de fondo.
# - ruta -> ubicación del archivo Fondo.jpeg
# No usa cargar_imagen porque es JPEG (no tiene
# transparencia) y se escala de otra forma.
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
# smoothscale -> aplica el nuevo tamaño al fondo.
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
# ALTO_ALICE -> 150 px (un cuarto de la ventana),
# deja espacio libre para moverse.
# --------------------------------------------------
ALTO_ALICE = 150

# --------------------------------------------------
# character_alice -> Alice.png escalada a ALTO_ALICE.
# Se usa el PNG en vez de Alice.jpeg porque el JPEG
# no guarda transparencia (su "fondo" es un
# cuadriculado blanco).
# --------------------------------------------------
character_alice = cargar_imagen("Alice.png", ALTO_ALICE)

# --------------------------------------------------
# ANCHO_ALICE -> el ancho que quedó tras escalarla.
# --------------------------------------------------
ANCHO_ALICE = character_alice.get_width()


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
# ENEMIGOS: LAS ZANAHORIAS (IMAGEN Y TAMAÑO)
# --------------------------------------------------

# --------------------------------------------------
# ALTO_CARROT -> 60 px. Todas las zanahorias usan
# esta misma medida.
# --------------------------------------------------
ALTO_CARROT = 60

# --------------------------------------------------
# carrot_img -> Carrot.png escalada a ALTO_CARROT.
# La imagen es alargada (unas 2.3 veces más ancha
# que alta), así que queda de unos 140 x 60. Se
# carga una sola vez y todas las zanahorias la
# comparten: por eso todas miden lo mismo.
# --------------------------------------------------
carrot_img = cargar_imagen("Carrot.png", ALTO_CARROT)

# --------------------------------------------------
# ANCHO_CARROT -> el ancho que quedó tras escalarla.
# --------------------------------------------------
ANCHO_CARROT = carrot_img.get_width()


# --------------------------------------------------
# ZANAHORIAS: LISTA, VELOCIDAD Y TEMPORIZADOR
# --------------------------------------------------

# --------------------------------------------------
# carrots -> lista con todas las zanahorias vivas.
# Cada zanahoria es un diccionario con su propia
# posición (su esquina superior izquierda):
#   {"x": 120, "y": -60}
# Empieza vacía; la primera se agrega antes del loop.
# --------------------------------------------------
carrots = []

# --------------------------------------------------
# speed_carrot -> 2.5, la mitad de la velocidad de
# Alice, para que no la alcancen inmediatamente y
# haya tiempo de escapar.
# --------------------------------------------------
speed_carrot = 2.5

# --------------------------------------------------
# NUEVO_CARROT -> un evento propio del juego.
# pygame.USEREVENT es el primer número libre para
# eventos que inventa el programador.
# --------------------------------------------------
NUEVO_CARROT = pygame.USEREVENT

# --------------------------------------------------
# pygame.time.set_timer(evento, milisegundos) ->
# pygame mete ese evento en la lista de eventos cada
# cierto tiempo, como si fuera una tecla. En el loop
# se revisa igual que QUIT o KEYDOWN.
# - NUEVO_CARROT        -> el evento que se lanza
# - TIEMPO_NUEVO_CARROT -> cada 5000 ms
# --------------------------------------------------
pygame.time.set_timer(NUEVO_CARROT, TIEMPO_NUEVO_CARROT)


# --------------------------------------------------
# BULLETS (IMAGEN Y TAMAÑO)
# --------------------------------------------------

# --------------------------------------------------
# ALTO_BULLET -> igual que ALTO_CARROT (60 px), para
# que el bullet sea del mismo tamaño que las
# zanahorias.
# --------------------------------------------------
ALTO_BULLET = ALTO_CARROT

# --------------------------------------------------
# bullet_img -> Bullet.png escalada a ALTO_BULLET
# (unos 137 x 60). Todos los bullets salen de esta
# misma imagen, así que todos miden lo mismo. El
# JPEG traía un cuadriculado que se veía como un
# rectángulo alrededor, por eso se usa el PNG.
# --------------------------------------------------
bullet_img = cargar_imagen("Bullet.png", ALTO_BULLET)


# --------------------------------------------------
# BULLETS: LISTA Y VELOCIDAD
# --------------------------------------------------

# --------------------------------------------------
# bullets -> lista con todos los bullets que van
# volando. Cada bullet es un diccionario:
# - "x", "y"               -> su CENTRO (no su
#   esquina), así es fácil lanzarlo desde el centro
#   de Alice y revisar si toca a una zanahoria
# - "cambio_x", "cambio_y" -> dirección con tamaño 1;
#   se calcula una sola vez al lanzarlo y ya no
#   cambia: por eso viaja en línea recta
# - "imagen"               -> bullet_img girada para
#   que la punta mire hacia su zanahoria
# --------------------------------------------------
bullets = []

# --------------------------------------------------
# speed_bullet -> 8 px por vuelta (480 px por
# segundo), siempre igual (velocidad constante);
# más rápido que Alice y que las zanahorias, pero lo
# bastante lento para verlo volar.
# --------------------------------------------------
speed_bullet = 8


# --------------------------------------------------
# FUNCIONES DE MATEMÁTICAS
# --------------------------------------------------

# --------------------------------------------------
# distancia(x1, y1, x2, y2) -> la línea recta entre
# dos puntos (teorema de Pitágoras):
#   distancia = raíz(dx² + dy²)  -> ** 0.5
# --------------------------------------------------
def distancia(x1, y1, x2, y2):
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

# --------------------------------------------------
# direccion_hacia(x1, y1, x2, y2) -> devuelve
# (cambio_x, cambio_y): la dirección del punto 1 al
# punto 2 con tamaño 1. Se obtiene dividiendo dx y
# dy entre la distancia; al multiplicarla por una
# velocidad se avanza siempre lo mismo, aunque sea
# en diagonal. La usan las zanahorias para perseguir
# a Alice y los bullets para apuntar.
# Si la distancia es 0 ya están en el mismo punto y
# devuelve (0, 0) (dividir entre 0 da error).
# --------------------------------------------------
def direccion_hacia(x1, y1, x2, y2):
    d = distancia(x1, y1, x2, y2)
    if d == 0:
        return 0, 0
    return (x2 - x1) / d, (y2 - y1) / d


# --------------------------------------------------
# FUNCIONES DE ALICE
# --------------------------------------------------

# --------------------------------------------------
# centro_alice() -> devuelve (x, y) del centro de
# Alice: esquina + mitad del tamaño.
# --------------------------------------------------
def centro_alice():
    return character_alice_x + ANCHO_ALICE / 2, character_alice_y + ALTO_ALICE / 2

# --------------------------------------------------
# limitar(valor, minimo, maximo) -> si el valor se
# pasa de un límite lo regresa a ese límite. Sirve
# para que Alice no salga de la ventana.
# --------------------------------------------------
def limitar(valor, minimo, maximo):
    if valor < minimo:
        return minimo
    if valor > maximo:
        return maximo
    return valor


# --------------------------------------------------
# FUNCIONES DE LAS ZANAHORIAS
# --------------------------------------------------

# --------------------------------------------------
# crear_carrot() -> agrega a la lista carrots una
# zanahoria nueva justo afuera de un borde elegido
# al azar, para que entre caminando a la pantalla.
# random.choice(lista) -> elige un elemento al azar.
# random.randint(inicio, fin) -> entero al azar
# entre inicio y fin (ambos incluidos).
# --------------------------------------------------
def crear_carrot():
    borde = random.choice(["arriba", "abajo", "izquierda", "derecha"])

    # ----------------------------------------------
    # arriba -> x al azar; y = -ALTO_CARROT, queda
    # escondida justo encima de la ventana
    # ----------------------------------------------
    if borde == "arriba":
        x = random.randint(0, ANCHO - ANCHO_CARROT)
        y = -ALTO_CARROT
    # ----------------------------------------------
    # abajo -> x al azar; y = ALTO, justo debajo
    # ----------------------------------------------
    elif borde == "abajo":
        x = random.randint(0, ANCHO - ANCHO_CARROT)
        y = ALTO
    # ----------------------------------------------
    # izquierda -> y al azar; x = -ANCHO_CARROT,
    # justo a la izquierda
    # ----------------------------------------------
    elif borde == "izquierda":
        x = -ANCHO_CARROT
        y = random.randint(0, ALTO - ALTO_CARROT)
    # ----------------------------------------------
    # derecha -> y al azar; x = ANCHO, justo a la
    # derecha
    # ----------------------------------------------
    else:
        x = ANCHO
        y = random.randint(0, ALTO - ALTO_CARROT)

    carrots.append({"x": x, "y": y})

# --------------------------------------------------
# centro_carrot(carrot) -> devuelve (x, y) del centro
# de una zanahoria: esquina + mitad del tamaño.
# --------------------------------------------------
def centro_carrot(carrot):
    return carrot["x"] + ANCHO_CARROT / 2, carrot["y"] + ALTO_CARROT / 2

# --------------------------------------------------
# rect_carrot(carrot) -> pygame.Rect(x, y, ancho,
# alto): el rectángulo que ocupa la zanahoria. Se
# usa para saber si un bullet la toca.
# --------------------------------------------------
def rect_carrot(carrot):
    return pygame.Rect(carrot["x"], carrot["y"], ANCHO_CARROT, ALTO_CARROT)

# --------------------------------------------------
# mover_carrots() -> cada zanahoria da un paso de
# speed_carrot píxeles hacia el centro de Alice.
# Cada una calcula su propia dirección, así llegan
# desde lados distintos.
# --------------------------------------------------
def mover_carrots():
    alice_x, alice_y = centro_alice()
    for carrot in carrots:
        carrot_x, carrot_y = centro_carrot(carrot)
        cambio_x, cambio_y = direccion_hacia(carrot_x, carrot_y, alice_x, alice_y)
        carrot["x"] += cambio_x * speed_carrot
        carrot["y"] += cambio_y * speed_carrot

# --------------------------------------------------
# carrot_mas_cercano(x, y) -> revisa todas las
# zanahorias y devuelve la que está más cerca del
# punto x, y. Si la lista está vacía devuelve None.
# - x, y -> punto desde donde se mide (Alice)
# --------------------------------------------------
def carrot_mas_cercano(x, y):
    mas_cercano = None
    menor_distancia = 0
    for carrot in carrots:
        carrot_x, carrot_y = centro_carrot(carrot)
        distancia_carrot = distancia(x, y, carrot_x, carrot_y)

        # ------------------------------------------
        # Si es la primera o está más cerca que la
        # mejor hasta ahora, se guarda.
        # ------------------------------------------
        if mas_cercano is None or distancia_carrot < menor_distancia:
            mas_cercano = carrot
            menor_distancia = distancia_carrot
    return mas_cercano

# --------------------------------------------------
# DISTANCIA_CHOQUE -> si el centro del bullet queda a
# menos de 30 px del centro de una zanahoria, se
# cuenta como golpe (la mitad de ALTO_CARROT).
# --------------------------------------------------
DISTANCIA_CHOQUE = 30

# --------------------------------------------------
# detectar_colisiones() -> revisa cada bullet contra
# cada zanahoria midiendo la distancia entre sus
# centros (teorema de Pitágoras, con distancia()).
# Si están a menos de DISTANCIA_CHOQUE, chocaron:
# el bullet no pasa a la lista nueva y la zanahoria
# se quita, así los dos desaparecen de la pantalla.
# global -> permite reemplazar las listas bullets y
# carrots que están fuera de la función.
# - bullets_restantes -> bullets que no chocaron
# - carrots_restantes -> copia de carrots; se le
#   quitan las zanahorias golpeadas
# --------------------------------------------------
def detectar_colisiones():
    global bullets, carrots

    bullets_restantes = []
    carrots_restantes = list(carrots)

    for bullet_actual in bullets:
        bullet_choco = False

        # ------------------------------------------
        # Se recorre carrots_restantes (y no
        # carrots) para que una zanahoria ya
        # golpeada no se pueda golpear dos veces en
        # la misma vuelta.
        # ------------------------------------------
        for carrot_actual in carrots_restantes:
            # --------------------------------------
            # Cada bullet y cada zanahoria es un
            # diccionario: se leen con ["x"] y ["y"]
            # (no con [0] y [1]). Del bullet ya se
            # guarda su centro; de la zanahoria se
            # obtiene con centro_carrot().
            # --------------------------------------
            carrot_x, carrot_y = centro_carrot(carrot_actual)
            distancia_choque = distancia(bullet_actual["x"], bullet_actual["y"], carrot_x, carrot_y)

            # --------------------------------------
            # Menos de DISTANCIA_CHOQUE -> colisión:
            # se quita la zanahoria y se deja de
            # revisar este bullet (break).
            # --------------------------------------
            if distancia_choque < DISTANCIA_CHOQUE:
                bullet_choco = True
                carrots_restantes.remove(carrot_actual)
                break

        # ------------------------------------------
        # Solo los bullets que no chocaron siguen
        # volando.
        # ------------------------------------------
        if not bullet_choco:
            bullets_restantes.append(bullet_actual)

    bullets = bullets_restantes
    carrots = carrots_restantes

# --------------------------------------------------
# FUNCIONES DE LOS BULLETS
# --------------------------------------------------

# --------------------------------------------------
# disparar() -> lanza un bullet desde el centro de
# Alice hacia la zanahoria más cercana. Si no hay
# zanahorias no hace nada.
# --------------------------------------------------
def disparar():
    bullet_x, bullet_y = centro_alice()
    objetivo = carrot_mas_cercano(bullet_x, bullet_y)
    if objetivo is None:
        return

    objetivo_x, objetivo_y = centro_carrot(objetivo)
    cambio_x, cambio_y = direccion_hacia(bullet_x, bullet_y, objetivo_x, objetivo_y)

    # ----------------------------------------------
    # math.atan2(y, x) -> el ángulo de la dirección.
    # Se usa -y porque en pygame la y crece hacia
    # abajo. math.degrees -> lo pasa a grados.
    # ----------------------------------------------
    angulo = math.degrees(math.atan2(-cambio_y, cambio_x))

    # ----------------------------------------------
    # pygame.transform.rotate(imagen, grados) -> gira
    # la imagen (la original mira a la derecha).
    # ----------------------------------------------
    imagen = pygame.transform.rotate(bullet_img, angulo)

    bullets.append({
        "x": bullet_x,
        "y": bullet_y,
        "cambio_x": cambio_x,
        "cambio_y": cambio_y,
        "imagen": imagen,
    })

# --------------------------------------------------
# fuera_de_pantalla(x, y) -> True si el punto ya
# salió de la ventana.
# --------------------------------------------------
def fuera_de_pantalla(x, y):
    return x < 0 or x > ANCHO or y < 0 or y > ALTO

# --------------------------------------------------
# mover_bullets() -> cada bullet avanza en su misma
# dirección y con la misma velocidad (línea recta y
# constante). Si falla y sale de la ventana, se
# quita de la lista.
# bullets[:] -> una copia de la lista; se recorre la
# copia para poder borrar de la original sin
# saltarse ningún bullet.
# --------------------------------------------------
def mover_bullets():
    for bullet in bullets[:]:
        bullet["x"] += bullet["cambio_x"] * speed_bullet
        bullet["y"] += bullet["cambio_y"] * speed_bullet
        if fuera_de_pantalla(bullet["x"], bullet["y"]):
            bullets.remove(bullet)

# --------------------------------------------------
# revisar_golpes() -> si el centro de un bullet está
# dentro de una zanahoria, se quitan los dos de sus
# listas.
# .collidepoint(x, y) -> True si el punto está
# dentro del rectángulo.
# break -> el bullet ya golpeó, no se revisan las
# demás zanahorias para ese bullet.
# --------------------------------------------------
def revisar_golpes():
    for bullet in bullets[:]:
        for carrot in carrots:
            if rect_carrot(carrot).collidepoint(bullet["x"], bullet["y"]):
                bullets.remove(bullet)
                carrots.remove(carrot)
                break


# --------------------------------------------------
# FUNCIONES PARA DIBUJAR
# --------------------------------------------------

# --------------------------------------------------
# pantalla.blit(imagen, (x, y)) -> pega una imagen
# sobre la pantalla en esa posición (la esquina
# superior izquierda de la imagen queda en x, y).
# --------------------------------------------------

# --------------------------------------------------
# dibujar_alice() -> dibuja a Alice.
# --------------------------------------------------
def dibujar_alice():
    pantalla.blit(character_alice, (character_alice_x, character_alice_y))

# --------------------------------------------------
# dibujar_carrots() -> dibuja todas las zanahorias,
# cada una en su posición, con la misma imagen.
# --------------------------------------------------
def dibujar_carrots():
    for carrot in carrots:
        pantalla.blit(carrot_img, (carrot["x"], carrot["y"]))

# --------------------------------------------------
# dibujar_bullets() -> dibuja todos los bullets.
# Como x, y son su centro, se le resta la mitad de
# su tamaño para saber dónde va la esquina superior
# izquierda.
# --------------------------------------------------
def dibujar_bullets():
    for bullet in bullets:
        imagen = bullet["imagen"]
        pantalla.blit(imagen, (bullet["x"] - imagen.get_width() / 2, bullet["y"] - imagen.get_height() / 2))


# --------------------------------------------------
# PRIMERA ZANAHORIA
# --------------------------------------------------

# --------------------------------------------------
# crear_carrot() -> la primera entra desde el
# inicio; las demás llegan cada 5 segundos.
# --------------------------------------------------
crear_carrot()

# Puntaje
puntaje = 0
fuente = pygame.font.Font(None, 36)  # Fuente predeterminada, tamaño 36

def dibujar_puntaje():
    texto = fuente.render(f"Puntaje: {puntaje}", True, (255, 255, 255))  # Color blanco
    pantalla.blit(texto, (10, 10))  # Dibuja el puntaje en la esquina superior izquierda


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
    # pygame.event.get() -> devuelve todo lo que pasó
    # desde la vuelta anterior (teclas, mouse, clic
    # en la X y el temporizador de zanahorias).
    # ----------------------------------------------
    for evento in pygame.event.get():
        # ------------------------------------------
        # QUIT -> clic en la X: se_ejecuta pasa a
        # False y el loop termina.
        # ------------------------------------------
        if evento.type == pygame.QUIT:
            se_ejecuta = False

        # ------------------------------------------
        # NUEVO_CARROT -> pasaron 5 segundos: entra
        # una zanahoria más.
        # ------------------------------------------
        if evento.type == NUEVO_CARROT:
            crear_carrot()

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
            # hacia la zanahoria más cercana.
            # --------------------------------------
            elif evento.key == pygame.K_RETURN or evento.key == pygame.K_KP_ENTER or evento.key == pygame.K_SPACE:
                disparar()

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
    # 4. MOVER A ALICE SIN SALIR DE LA VENTANA
    # ----------------------------------------------

    # ----------------------------------------------
    # Nueva posición = posición + dirección * velocidad,
    # y limitar() la regresa al borde si se pasa. Se
    # resta su tamaño porque x, y marcan la esquina
    # superior izquierda de la imagen.
    # - x: de 0 a ANCHO - ANCHO_ALICE
    # - y: de 0 a ALTO - ALTO_ALICE
    # ----------------------------------------------
    character_alice_x = limitar(character_alice_x + character_alice_cambio_x * speed_character_alice, 0, ANCHO - ANCHO_ALICE)
    character_alice_y = limitar(character_alice_y + character_alice_cambio_y * speed_character_alice, 0, ALTO - ALTO_ALICE)

    # ----------------------------------------------
    # 5. LAS ZANAHORIAS PERSIGUEN A ALICE
    # ----------------------------------------------
    mover_carrots()

    # ----------------------------------------------
    # 6. MOVER LOS BULLETS
    # ----------------------------------------------
    mover_bullets()

    # ----------------------------------------------
    # 7. LOS BULLETS GOLPEAN A LAS ZANAHORIAS
    # ----------------------------------------------
    revisar_golpes()

    # ----------------------------------------------
    # detectar_colisiones() -> segunda revisión, por
    # distancia entre centros: si un bullet llega a
    # menos de 30 px de una zanahoria, los dos
    # desaparecen.
    # ----------------------------------------------
    detectar_colisiones()

    # ----------------------------------------------
    # 8. DIBUJAR EL CUADRO
    # ----------------------------------------------

    # ----------------------------------------------
    # El orden importa: lo que se dibuja después
    # queda encima.
    # - fondo, en (fondo_x, 0) -> centrado
    # - Alice, las zanahorias y los bullets
    # ----------------------------------------------
    pantalla.blit(fondo, (fondo_x, 0))
    dibujar_alice()
    dibujar_carrots()
    dibujar_bullets()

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
