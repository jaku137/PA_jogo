import pygame.sprite

passaro = pygame.image.load('./asset/passaro_.png').convert_alpha()

class Passaro(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.img_passaro = []
        for i in range(4):
            img = passaro.subsurface((i * 32, 0), (32, 34))
            self.img_passaro.append(img)

        self.index_lista = 0
        self.imgem_animada = self.img_passaro[self.index_lista]
        self.rect = self.imagem_animada.get_rect()
        self.rect.center = (100, 100)
    def update(self):
        if self.index_lista > 3:
            self.index_lista = 0

        self.index_lista += 0.30
        self.imgem_animada = self.img_passaro[int(self.index_lista)]


