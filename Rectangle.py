import pygame
pygame.init()
screen = pygame.display.set_mode((400, 300))
running = False
while not running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = True
    pygame.draw.rect(screen, (125, 0, 225), pygame.Rect(50, 50, 200, 100))
    pygame.display.flip()