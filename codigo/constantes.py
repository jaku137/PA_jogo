import pygame

janela_alt = 576
janela_larg = 324

azul_escuro = (46, 110, 161)
azul_claro = (153, 217, 234)
cinza = (107, 107, 107)

opcao_menu = ["Start", "Exit"]

velocidade_entity = {
    'fundo_camada1': 0,
    'fundo_camada2': 0.45,
    'fundo_camada3': 0.50,
    'fundo_camada4': 0.60,
    'passaroObstaculo_': 0.70
}

inimigo = pygame.USEREVENT + 1
