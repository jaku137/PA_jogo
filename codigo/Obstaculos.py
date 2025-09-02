import pygame
from codigo.Entity import Entity
from codigo.caminhos import caminho_asset


class Obstaculo(Entity):
    def __init__(self, nome: str, pos: tuple, frame_largura: int, frame_altura: int, num_quadros: int):

        super().__init__(nome, pos)
        self.sprite_sheet = pygame.image.load(caminho_asset(nome + '.png')).convert_alpha()

        self.img_obstaculo = []
        for i in range(num_quadros):
            img = self.sprite_sheet.subsurface(
                (i * frame_largura, 0),
                (frame_largura, frame_altura)
            )

            img = pygame.transform.scale(img, (frame_largura * 2, frame_altura * 2))
            self.img_obstaculo.append(img)

        self.index_lista = 0
        self.tempo_animacao = 0
        self.velocidade_animacao = 12

        self.surf = self.img_obstaculo[self.index_lista]
        self.rect = self.surf.get_rect(center=pos)

        self.mask = pygame.mask.from_surface(self.surf)

        self.velocidade_movimento = 4

    def mover(self):
        self.rect.x -= self.velocidade_movimento

    def animar(self):
        if self.tempo_animacao >= self.velocidade_animacao:
            self.index_lista = (self.index_lista + 1) % len(self.img_obstaculo)
            self.surf = self.img_obstaculo[self.index_lista]
            self.tempo_animacao = 0

        self.mask = pygame.mask.from_surface(self.surf)

