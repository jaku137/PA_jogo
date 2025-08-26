import pygame
from codigo.Menu import Menu
import pygame.sprite


janela_alt = 576
janela_larg = 324


class Jogo:
    def __init__(self):
        pygame.init()
        self.janela = pygame.display.set_mode(size=(janela_alt, janela_larg))

    def run(self):
        while True:
            menu = Menu(self.janela)
            menu.run()
            pass
