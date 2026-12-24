import pygame
from face.draw_face import draw_face
from face.faces import IDLE, LISTENING, THINKING, TALKING
from face.blink import get_openness
from face.mouth import get_mouth_openness

WIDTH, HEIGHT = 1280, 720

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))

running = True
current_face = IDLE
clock = pygame.time.Clock()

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
    openness = get_openness(pygame.time.get_ticks())
    mouth_openness = get_mouth_openness(pygame.time.get_ticks())
    draw_face(screen, current_face, openness, mouth_openness)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
