import pygame

WIDTH, HEIGHT = 1280, 720
BG_COLOR = (8, 11, 18)

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(BG_COLOR)
    pygame.display.flip()

pygame.quit()
