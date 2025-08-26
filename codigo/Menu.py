import pygame.image
from pygame.font import Font
from pygame import Surface, Rect
import os

janela_alt = 576
janela_larg = 324


class Menu:
    def __init__(self, janela):
        self.janela = janela
        self.surface = pygame.image.load('./asset/orig.png').convert_alpha()
        self.rect = self.surface.get_rect(left=0, top=0)

    def run(self, ):
        pygame.mixer_music.load('./asset/som_de_fundo.wav')
        pygame.mixer_music.play(-1)
        while True:

            self.janela.blit(source=self.surface, dest=self.rect)
            self.texto_menu(text_size=20, text="Blue Bird", text_color=(46, 110, 161),
                            text_center_pos=(janela_larg - 40, 70))
            self.texto_menu(text_size=20, text="Game", text_color=(46, 110, 161),
                            text_center_pos=((janela_larg - 40), 95))

            self.texto_menu(text_size=16, text="Start", text_color=(133, 133, 133),
                            text_center_pos=((janela_larg - 40), 170))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()  # fecha janela
                    quit()  # encerra pygame

    def texto_menu(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):
        nome_fonte = pygame.font.match_font("PressStart2P-Regular")

        # Se encontrar a fonte, usa-a. Caso contrário, usa uma fonte padrão.
        if nome_fonte:
            print("encontrada")
        else:
            print("Fonte 'Jersey 15' não encontrada. A usar uma fonte padrão.")

        text_font: Font = pygame.font.SysFont('PressStart2P-Regular', text_size)
        text_surf: Surface = text_font.render(text, True, text_color).convert_alpha()
        text_rect: Rect = text_surf.get_rect(center=text_center_pos)
        self.janela.blit(source=text_surf, dest=text_rect)
