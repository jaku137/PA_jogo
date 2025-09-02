import sys
import pygame.image
from codigo import Entity
from codigo.FabricaEnt import FabricaEnt
from codigo.Passaro import Passaro
from codigo.constantes import inimigo


class Bluebirdgame:
    def __init__(self, janela, nome, game_mode):

        self.relogio = None
        self.janela = janela
        self.nome = nome
        self.game_mode = game_mode

        self.lista_entity: list[Entity] = []
        self.lista_entity.extend(FabricaEnt.get_entity('fundo_camada'))
        self.lista_entity.append(FabricaEnt.get_entity('passaro_'))

        self.passaro_jogador = next((ent for ent in self.lista_entity if isinstance(ent, Passaro)), None)

        pygame.time.set_timer(inimigo, 2500)

    def run(self):
        self.relogio = pygame.time.Clock()
        while True:
            self.relogio.tick(60)

            # mover entidades
            for elemento_entity in self.lista_entity:
                elemento_entity.mover()

                # animar o pássaro
                if isinstance(elemento_entity, Passaro):
                    elemento_entity.animar()

            # eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()

                if event.type == inimigo:
                    self.lista_entity.append(FabricaEnt.get_entity('passaroObstaculo_'))

                    self.lista_entity.append(FabricaEnt.get_entity('passaroObstaculo_'))

            self.janela.fill((0, 0, 0))

            for elemento_entity in self.lista_entity:
                self.janela.blit(source=elemento_entity.surf, dest=elemento_entity.rect)

            pygame.display.flip()

