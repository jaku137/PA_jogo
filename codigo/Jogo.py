import pygame
from codigo.Bluebirdgame import Bluebirdgame
from codigo.Menu import Menu
import pygame.sprite
from codigo.constantes import opcao_menu, janela_larg, janela_alt


class Jogo:
    def __init__(self):
        pygame.init()
        self.janela = pygame.display.set_mode(size=(janela_alt, janela_larg))

    def run(self):
        while True:
            menu = Menu(self.janela)
            opcao_escolhida = menu.run()

            if opcao_escolhida == opcao_menu[0]:
                pontos = [0]
                bluebirdgame = Bluebirdgame(self.janela, 'bbg', opcao_escolhida)
                bbg_retorno = bluebirdgame.run()

            elif opcao_escolhida == 'Exit':
                pygame.quit()
                quit()
            else:
                pygame.quit()
