import pygame
import random
import os
import sys

pygame.init()
pygame.mixer.init()

# =============================
# CONFIGURACIÓN
# =============================
ANCHO = 800
ALTO = 600
FPS = 60

pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("¡Qué Cerdo! 🐷🚀")
reloj = pygame.time.Clock()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# =============================
# CARGAR RECURSOS
# =============================
def cargar_imagen(nombre, tamaño=None):
    ruta = os.path.join(BASE_DIR, "assets", nombre)
    img = pygame.image.load(ruta).convert_alpha()
    if tamaño:
        img = pygame.transform.scale(img, tamaño)
    return img

fondo = pygame.transform.scale(
    pygame.image.load(os.path.join(BASE_DIR, "assets", "bg.png")).convert(),
    (ANCHO, ALTO)
)

sonido_disparo = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "disparo.wav"))
sonido_explosion = pygame.mixer.Sound(os.path.join(BASE_DIR, "assets", "explosion.wav"))

pygame.mixer.music.load(os.path.join(BASE_DIR, "assets", "musica.mp3"))
pygame.mixer.music.set_volume(0.4)
pygame.mixer.music.play(-1)

# =============================
# CLASES
# =============================
class Jugador(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = cargar_imagen("nave_rtype.png", (60, 50))
        self.rect = self.image.get_rect(center=(ANCHO//2, ALTO-40))
        self.velocidad = 6
        self.vidas = 3

    def update(self):
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT]:
            self.rect.x -= self.velocidad
        if teclas[pygame.K_RIGHT]:
            self.rect.x += self.velocidad

        self.rect.clamp_ip(pantalla.get_rect())


class Bala(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = cargar_imagen("bala.png", (12, 28))
        self.rect = self.image.get_rect(center=(x, y))
        self.velocidad = -10

    def update(self):
        self.rect.y += self.velocidad
        if self.rect.bottom < 0:
            self.kill()


class Enemigo(pygame.sprite.Sprite):
    direccion = 1

    def __init__(self, x, y):
        super().__init__()
        self.image = cargar_imagen("cerdito.png", (50, 40))
        self.rect = self.image.get_rect(topleft=(x, y))
        self.velocidad = 2

    def update(self):
        self.rect.x += self.velocidad * Enemigo.direccion
        if self.rect.right >= ANCHO or self.rect.left <= 0:
            Enemigo.direccion *= -1
            for e in enemigos:
                e.rect.y += 30


class Jefe(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = cargar_imagen("jefe.png", (120, 100))
        self.rect = self.image.get_rect(center=(ANCHO//2, 100))
        self.vida = 20
        self.velocidad = 3

    def update(self):
        self.rect.x += self.velocidad
        if self.rect.right >= ANCHO or self.rect.left <= 0:
            self.velocidad *= -1


class Explosion(pygame.sprite.Sprite):
    def __init__(self, center):
        super().__init__()
        self.image = cargar_imagen("explosion.png", (60, 60))
        self.rect = self.image.get_rect(center=center)
        self.timer = 20

    def update(self):
        self.timer -= 1
        if self.timer <= 0:
            self.kill()


# =============================
# FUNCIONES
# =============================
def crear_enemigos():
    enemigos.empty()
    balas.empty()
    todos.empty()
    todos.add(jugador)

    filas = 3
    columnas = 6
    espacio_x = 80
    espacio_y = 60
    inicio_x = 100
    inicio_y = 80

    for fila in range(filas):
        for col in range(columnas):
            e = Enemigo(inicio_x + col*espacio_x, inicio_y + fila*espacio_y)
            enemigos.add(e)
            todos.add(e)


def dibujar_texto_caja(texto, fuente, color, x, y):
    # Renderizar texto
    superficie_texto = fuente.render(texto, True, color)
    # Crear fondo blanco
    rect_fondo = pygame.Rect(0,0, superficie_texto.get_width()+20, superficie_texto.get_height()+10)
    rect_fondo.center = (x, y)
    pygame.draw.rect(pantalla, (255,255,255), rect_fondo)
    pantalla.blit(superficie_texto, (rect_fondo.x+10, rect_fondo.y+5))


# =============================
# GRUPOS
# =============================
todos = pygame.sprite.Group()
enemigos = pygame.sprite.Group()
balas = pygame.sprite.Group()
explosiones = pygame.sprite.Group()

jugador = Jugador()
todos.add(jugador)
crear_enemigos()

puntuacion = 0
nivel = 1
estado = "menu"  # menu, jugando, gameover, victoria

fuente_grande = pygame.font.SysFont("Arial", 50)
fuente_peq = pygame.font.SysFont("Arial", 25)

# =============================
# BUCLE PRINCIPAL
# =============================
while True:
    reloj.tick(FPS)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if estado == "menu":
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_RETURN:
                estado = "jugando"

        elif estado == "jugando":
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                bala = Bala(jugador.rect.centerx, jugador.rect.top)
                balas.add(bala)
                todos.add(bala)
                sonido_disparo.play()

        elif estado in ["gameover", "victoria"]:
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_RETURN:
                    # Reiniciar
                    puntuacion = 0
                    jugador.vidas = 3
                    nivel = 1
                    estado = "jugando"
                    todos.empty()
                    enemigos.empty()
                    balas.empty()
                    jugador.rect.center = (ANCHO//2, ALTO-40)
                    todos.add(jugador)
                    crear_enemigos()
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

    if estado == "jugando":
        todos.update()
        explosiones.update()

        impactos = pygame.sprite.groupcollide(enemigos, balas, True, True)
        for impacto in impactos:
            puntuacion += 10
            sonido_explosion.play()
            exp = Explosion(impacto.rect.center)
            explosiones.add(exp)
            todos.add(exp)

        if len(enemigos) == 0 and nivel == 1:
            jefe = Jefe()
            todos.add(jefe)
            enemigos.add(jefe)
            nivel = 2

        if pygame.sprite.spritecollide(jugador, enemigos, False):
            jugador.vidas -= 1
            if jugador.vidas <= 0:
                estado = "gameover"

        if nivel == 2 and len(enemigos) == 0:
            estado = "victoria"

    # =============================
    # DIBUJAR
    # =============================
    pantalla.blit(fondo, (0, 0))
    todos.draw(pantalla)

    pantalla.blit(fuente_peq.render(f"Puntos: {puntuacion}", True, (255,255,255)), (10,10))
    pantalla.blit(fuente_peq.render(f"Vidas: {jugador.vidas}", True, (255,255,255)), (10,40))

    if estado == "menu":
        dibujar_texto_caja("¡BIENVENIDO, PUERCO!", fuente_grande, (0,0,0), ANCHO//2, ALTO//2 - 50)
        dibujar_texto_caja("Presiona ENTER para empezar", fuente_peq, (0,0,0), ANCHO//2, ALTO//2 + 20)

    if estado == "gameover":
        dibujar_texto_caja("GAME OVER, ERES UN PUERCO", fuente_grande, (255,0,0), ANCHO//2, ALTO//2)
        dibujar_texto_caja("ENTER = Reiniciar | ESC = Salir", fuente_peq, (0,0,0), ANCHO//2, ALTO//2 + 60)

    if estado == "victoria":
        dibujar_texto_caja("¡VICTORIA, ERES UN PUERCO!", fuente_grande, (0,255,0), ANCHO//2, ALTO//2)
        dibujar_texto_caja("ENTER = Reiniciar | ESC = Salir", fuente_peq, (0,0,0), ANCHO//2, ALTO//2 + 60)

    pygame.display.flip()
