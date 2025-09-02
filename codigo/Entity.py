from abc import ABC, abstractmethod
import pygame.image


class Entity(ABC):
    def __init__(self, nome: str, pos: tuple):
        self.nome = nome
        self.surf = pygame.image.load('./asset/' + nome + '.png').convert_alpha()
        self.rect = self.surf.get_rect(left=pos[0], top=pos[1])

    @abstractmethod
    def mover(self):
        pass
