import random
from codigo.Fundo import Fundo
from codigo.Obstaculos import Obstaculo
from codigo.Passaro import Passaro
from codigo.constantes import janela_larg, janela_alt


class FabricaEnt:
    @staticmethod
    def get_entity(entity_nome: str):
        match entity_nome:
            case 'fundo_camada':
                lista_fundos = []
                for i in range(1, 4, 1):
                    lista_fundos.append(Fundo(nome=f'fundo_camada{i}', pos=(0, 0)))
                    lista_fundos.append(Fundo(nome=f'fundo_camada{i}', pos=(lista_fundos[-1].rect.width, 0)))
                return lista_fundos

            case 'passaro_':
                frame_largura = 32
                frame_altura = 34
                num_quadros = 4
                pos_y = janela_alt // 2

                return Passaro(
                    nome='passaro_',
                    pos=(100, pos_y),
                    frame_largura=frame_largura,
                    frame_altura=frame_altura,
                    num_quadros=num_quadros
                )

            case 'passaroObstaculo_':
                frame_largura = 32
                frame_altura = 32
                num_quadros = 4

                return Obstaculo(
                    nome='passaroObstaculo_',
                    pos=(janela_larg + 10, random.randint(30, janela_alt - 20)),
                    frame_largura=frame_largura,
                    frame_altura=frame_altura,
                    num_quadros=num_quadros
                )
