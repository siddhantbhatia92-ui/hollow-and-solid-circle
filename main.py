import pygame
pygame.init()
screen = pygame.display.set_mode((400,400))
pygame.display.set_caption("Basic Pygame")
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        pygame.draw.circle(screen,(0,255,0), (100,120),20,1)
        pygame.draw.circle(screen,(255,0,0), (20, 30), 20, 0)
        pygame.display.flip()
pygame.quit()