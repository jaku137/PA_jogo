import pygame.image
from pygame.font import Font
from pygame import Surface, Rect

from codigo.constantes import azul_claro, cinza, azul_escuro, janela_alt, janela_larg, opcao_menu

pygame.display.set_caption("Blue Bird Game")


class Menu:
    def __init__(self, janela):
        self.janela = janela
        self.surface = pygame.image.load('./asset/orig.png').convert_alpha()
        self.rect = self.surface.get_rect(left=0, top=0)

    def run(self, ):
        op_menu = 0
        pygame.mixer_music.load('./asset/som_de_fundo.wav')
        pygame.mixer_music.play(-1)

        while True:

            self.janela.blit(source=self.surface, dest=self.rect)
            self.texto_menu(text_size=20, text="Blue Bird", text_color=azul_escuro,
                            text_center_pos=(janela_larg - 40, 65))
            self.texto_menu(text_size=20, text="Game", text_color=azul_escuro,
                            text_center_pos=((janela_larg - 40), 90))
            for i in range(len(opcao_menu)):
                # muda cor da opção selecionada
                if i == op_menu:
                    cor = azul_claro
                else:
                    cor = cinza

                self.texto_menu(text_size=12, text=opcao_menu[i], text_color=cor,
                                text_center_pos=(janela_larg - 40, 230 + 20 * i))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()  # fecha janela
                    quit()  # encerra pygame

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_DOWN:
                        if op_menu < len(opcao_menu) - 1:
                            op_menu += 1
                        else:
                            op_menu = 0
                    if event.key == pygame.K_UP:
                        if op_menu > 0:
                            op_menu -= 1
                        else:
                            op_menu = len(opcao_menu) - 1
                    if event.key == pygame.K_RETURN:
                        return opcao_menu[op_menu]

    def texto_menu(self, text_size: int, text: str, text_color: tuple, text_center_pos: tuple):

        fonte_texto: Font = pygame.font.SysFont('PressStart2P-Regular', text_size)
        texto_surface: Surface = fonte_texto.render(text, True, text_color).convert_alpha()
        text_rect: Rect = texto_surface.get_rect(center=text_center_pos)
        self.janela.blit(source=texto_surface, dest=text_rect)
