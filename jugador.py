import pygame
from entidad import Entidad


class Jugador(Entidad):
    def __init__(self, x, y, ruta_imagen):
        super().__init__(x, y)
        self.x_inicial = x
        self.y_inicial = y
        self.radio = 15
        self.velocidad_y = 0
        self.gravedad = 0.4   # antes 0.5 (cae un poco más lento)
        self.impulso = -8
        self.color = (220, 40, 40)
        self.imagen = self._cargar_imagen(ruta_imagen)

    def _cargar_imagen(self, ruta):
        try:
            imagen = pygame.image.load(ruta).convert_alpha()
            return pygame.transform.smoothscale(
                imagen, (self.radio * 2 + 14, self.radio * 2)
            )
        except (pygame.error, FileNotFoundError):
            return None  # si no hay imagen, se dibuja el círculo rojo

    def saltar(self):
        self.velocidad_y = self.impulso

    def actualizar(self):
        self.velocidad_y += self.gravedad
        self.y += self.velocidad_y

    def dibujar(self, pantalla):
        if self.imagen is None:
            pygame.draw.circle(
                pantalla, self.color, (int(self.x), int(self.y)), self.radio
            )
            return
        # El pájaro se inclina según su velocidad
        angulo = max(-70, min(30, -self.velocidad_y * 3))
        imagen_rotada = pygame.transform.rotate(self.imagen, angulo)
        rect = imagen_rotada.get_rect(center=(int(self.x), int(self.y)))
        pantalla.blit(imagen_rotada, rect)

    def obtener_rectangulo(self):
        # Hitbox
        return pygame.Rect(
            self.x - self.radio,
            self.y - self.radio,
            self.radio * 2,
            self.radio * 2,
        )

    def reiniciar(self):
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.velocidad_y = 0
