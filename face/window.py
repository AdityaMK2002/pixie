import pygame
from face.draw_face import draw_face
from face.faces import IDLE, LISTENING, THINKING, TALKING

WIDTH, HEIGHT = 1280, 720

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))

running = True
current_face = IDLE

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                current_face = IDLE
            if event.key == pygame.K_2:
                current_face = LISTENING
            if event.key == pygame.K_3:
                current_face = THINKING
            if event.key == pygame.K_4:
                current_face = TALKING
    draw_face(screen, current_face)
    pygame.display.flip()

pygame.quit()
