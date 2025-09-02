from codigo.Entity import Entity
from codigo.constantes import janela_larg


class Fundo(Entity):
    def __init__(self, nome: str, pos: tuple):
        super().__init__(nome, pos)

    def mover(self):
        self.rect.centerx -= 0.60
        if self.rect.right <= 0:
            self.rect.x += self.rect.width * 2


"""        
ver 2
if self.rect.topright[0] < 0:
            self.rect.x = janela_larg
        self.rect.x -= 8
        
        
        
        
        #ver 1
        self.rect.centerx -= 0.60
        if self.rect.right <= 0:
            self.rect.left = janela_larg
"""
