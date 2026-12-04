import os
import pygame
from fondo import Fondo
from jugador import Jugador
from obstaculo import ParTuberias

CARPETA = os.path.dirname(os.path.abspath(__file__))
RUTA_FONDO = os.path.join(CARPETA, "assets", "fondo.png")
RUTA_PAJARO = os.path.join(CARPETA, "assets", "pajaro.png")


class Juego:
    PUNTOS_DIFICULTAD = 5  # a partir de aquí (más de 5) sube la dificultad

    def __init__(self):
        pygame.init()
        self.ancho = 800
        self.alto = 600
        self.pantalla = pygame.display.set_mode((self.ancho, self.alto))
        pygame.display.set_caption("Flappy Bird - Proyecto Final")
        self.reloj = pygame.time.Clock()

        self.fuente = pygame.font.SysFont("Arial", 48, bold=True)
        self.fuente_chica = pygame.font.SysFont("Arial", 24)

        # COMPOSICIÓN: Juego "tiene un" Fondo, "tiene un" Jugador, etc.
        self.fondo = Fondo(RUTA_FONDO, self.ancho, self.alto)
        self.jugador = Jugador(150, self.alto // 2, RUTA_PAJARO)
        self.obstaculos = []
        self.puntos = 0
        self.estado = "JUGANDO"  # "JUGANDO" o "GAME_END"

        self.crear_obstaculo()

    def crear_obstaculo(self):
        # Si ya pasó el umbral de puntos, el hueco aparece a alturas distintas
        dificil = self.puntos > self.PUNTOS_DIFICULTAD
        self.obstaculos.append(ParTuberias(self.ancho, self.alto, dificil))

    def reiniciar_partida(self):
        self.jugador.reiniciar()
        self.obstaculos.clear()
        self.puntos = 0
        self.estado = "JUGANDO"
        self.crear_obstaculo()

    def manejar_eventos(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return False
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    if self.estado == "JUGANDO":
                        self.jugador.saltar()
                    elif self.estado == "GAME_END":
                        self.reiniciar_partida()
                if evento.key == pygame.K_ESCAPE:
                    return False
        return True

    def actualizar(self):
        if self.estado != "JUGANDO":
            return

        self.fondo.actualizar()
        self.jugador.actualizar()

        # Salir por arriba o por abajo
        if (self.jugador.y - self.jugador.radio <= 0
                or self.jugador.y + self.jugador.radio >= self.alto):
            self.estado = "GAME_END"
            return

        rect_jugador = self.jugador.obtener_rectangulo()
        for obs in self.obstaculos:
            obs.actualizar()
            if obs.colisiona_con(rect_jugador):
                self.estado = "GAME_END"
                return
            if not obs.pasado and obs.x + obs.ancho < self.jugador.x:
                obs.pasado = True
                self.puntos += 1

        # Nuevo obstáculo cuando el último avanzó lo suficiente
        if self.obstaculos and self.obstaculos[-1].x < self.ancho - 280:
            self.crear_obstaculo()

        self.obstaculos = [o for o in self.obstaculos if not o.fuera_de_pantalla()]

    def dibujar(self):
        self.fondo.dibujar(self.pantalla)
        for obs in self.obstaculos:
            obs.dibujar(self.pantalla)
        self.jugador.dibujar(self.pantalla)

        # Puntaje con sombra para que se lea sobre cualquier fondo
        texto = f"Puntos: {self.puntos}"
        sombra = self.fuente_chica.render(texto, True, (0, 0, 0))
        puntos = self.fuente_chica.render(texto, True, (255, 255, 255))
        self.pantalla.blit(sombra, (22, 22))
        self.pantalla.blit(puntos, (20, 20))

        if self.estado == "GAME_END":
            texto_fin = self.fuente.render("Game end", True, (200, 30, 30))
            texto_reintentar = self.fuente_chica.render(
                "Presiona ESPACIO para reiniciar", True, (255, 255, 255)
            )
            rect_fin = texto_fin.get_rect(center=(self.ancho // 2, self.alto // 2 - 20))
            rect_re = texto_reintentar.get_rect(center=(self.ancho // 2, self.alto // 2 + 30))
            self.pantalla.blit(texto_fin, rect_fin)
            self.pantalla.blit(texto_reintentar, rect_re)

        pygame.display.flip()

    def ejecutar(self):
        corriendo = True
        while corriendo:
            corriendo = self.manejar_eventos()
            self.actualizar()
            self.dibujar()
            self.reloj.tick(60)
        pygame.quit()
