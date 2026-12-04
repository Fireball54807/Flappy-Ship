from abc import ABC, abstractmethod

class Entidad(ABC):

    def __init__(self, x, y):
        self.x = x
        self.y = y

    @abstractmethod
    def actualizar(self):
        pass

    @abstractmethod
    def dibujar(self, pantalla):
        pass