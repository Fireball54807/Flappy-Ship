import pygame
from entidad import Entidad


class Fondo(Entidad):
    def __init__(self, ruta_imagen, ancho, alto, velocidad=0):
        super().__init__(0, 0)
        self.ancho = ancho
        self.velocidad = velocidad  # 0 = fondo estático
        try:
            imagen = pygame.image.load(ruta_imagen).convert()
            self.imagen = pygame.transform.scale(imagen, (ancho, alto))
        except (pygame.error, FileNotFoundError):
            # si no se encuentra la imagen
            self.imagen = pygame.Surface((ancho, alto))
            self.imagen.fill((135, 206, 235))

    def actualizar(self):
        self.x -= self.velocidad
        if self.x <= -self.ancho:
            self.x = 0

    def dibujar(self, pantalla):
        pantalla.blit(self.imagen, (int(self.x), 0))
        if self.velocidad > 0:
            pantalla.blit(self.imagen, (int(self.x) + self.ancho, 0))
