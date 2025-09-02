import pygame
from codigo.Entity import Entity
from codigo.constantes import janela_larg
from codigo.caminhos import caminho_asset


class Passaro(Entity):
    def __init__(self, nome: str, pos: tuple, frame_largura: int, frame_altura: int, num_quadros: int):
        super().__init__(nome, pos)
        self.sprite_sheet = pygame.image.load(caminho_asset(nome + '.png')).convert_alpha()
        self.img_passaro = []
        for i in range(num_quadros):
            img = self.sprite_sheet.subsurface(
                (i * frame_largura, 0),
                (frame_largura, frame_altura)
            )
            img = pygame.transform.scale(img, (frame_largura * 2, frame_altura * 2))
            self.img_passaro.append(img)

        self.index_lista = 0
        self.tempo_animacao = 0
        self.velocidade_animacao = 10

        self.surf = self.img_passaro[self.index_lista]
        self.rect = self.surf.get_rect(center=pos)
        self.mask = pygame.mask.from_surface(self.surf)

    def mover(self):
        teclas_pressionadas = pygame.key.get_pressed()
        if teclas_pressionadas[pygame.K_UP] and self.rect.top > 0:
            self.rect.centery -= 1
        if teclas_pressionadas[pygame.K_DOWN] and self.rect.bottom < janela_larg:
            self.rect.centery += 1

    def animar(self):
        self.tempo_animacao += 1
        if self.tempo_animacao >= self.velocidade_animacao:
            self.index_lista = (self.index_lista + 1) % len(self.img_passaro)
            self.surf = self.img_passaro[self.index_lista]
            self.tempo_animacao = 0
            self.mask = pygame.mask.from_surface(self.surf)

