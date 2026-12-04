import random
import pygame
from entidad import Entidad


class ParTuberias(Entidad):
    # Atributos
    COLORES = [
        (70, 160, 90),    # verde
        (220, 90, 60),    # naranja
        (70, 120, 210),   # azul
        (160, 80, 200),   # morado
        (230, 190, 40),   # amarillo
    ]
    ALTO_TAPA = 24
    SOBRESALE_TAPA = 5

    def __init__(self, x, alto_ventana, aleatorio=False):
        super().__init__(x, 0)
        self.ancho = 60
        self.alto_hueco = 160
        self.velocidad_x = 4
        self.pasado = False

        # Color aleatorio y versión oscura para el borde
        self.color = random.choice(self.COLORES)
        self.color_borde = tuple(int(c * 0.6) for c in self.color)

        # Dificultad
        if aleatorio:
            margen = 80  # mínimo de tubería arriba y abajo
            minimo = margen + self.alto_hueco // 2
            maximo = alto_ventana - margen - self.alto_hueco // 2
            self.centro_hueco = random.randint(minimo, maximo)
        else:
            self.centro_hueco = alto_ventana // 2

        alto_arriba = self.centro_hueco - self.alto_hueco // 2
        y_abajo = self.centro_hueco + self.alto_hueco // 2
        alto_abajo = alto_ventana - y_abajo

        self.rect_arriba = pygame.Rect(self.x, 0, self.ancho, alto_arriba)
        self.rect_abajo = pygame.Rect(self.x, y_abajo, self.ancho, alto_abajo)
     ##moverse
    def actualizar(self):
        self.x -= self.velocidad_x
        self.rect_arriba.x = int(self.x)
        self.rect_abajo.x = int(self.x)

    def _dibujar_tuberia(self, pantalla, rect, tapa_abajo):
        """Dibuja una tubería (cuerpo + borde + tapa). Método auxiliar."""
        pygame.draw.rect(pantalla, self.color, rect)
        pygame.draw.rect(pantalla, self.color_borde, rect, 3)

        y_tapa = rect.bottom - self.ALTO_TAPA if tapa_abajo else rect.top
        tapa = pygame.Rect(
            rect.x - self.SOBRESALE_TAPA,
            y_tapa,
            self.ancho + self.SOBRESALE_TAPA * 2,
            self.ALTO_TAPA,
        )
        pygame.draw.rect(pantalla, self.color, tapa)
        pygame.draw.rect(pantalla, self.color_borde, tapa, 3)

    def dibujar(self, pantalla):
        self._dibujar_tuberia(pantalla, self.rect_arriba, tapa_abajo=True)
        self._dibujar_tuberia(pantalla, self.rect_abajo, tapa_abajo=False)

    def colisiona_con(self, rect_jugador):
        return (
            self.rect_arriba.colliderect(rect_jugador)
            or self.rect_abajo.colliderect(rect_jugador)
        )
     ##borrar por fuera de pantalla
    def fuera_de_pantalla(self):
        return self.x + self.ancho < 0
