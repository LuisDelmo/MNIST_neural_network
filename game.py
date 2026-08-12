import pygame

pygame.init()
screen = pygame.display.set_mode((252, 252))
clock = pygame.time.Clock()
running = True

while running:
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill('black')
