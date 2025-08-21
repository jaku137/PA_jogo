import pygame

pygame.init()
window = pygame.display.set_mode(size = (500, 300))

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit() #fecha janela
            quit() #encerra pygame


