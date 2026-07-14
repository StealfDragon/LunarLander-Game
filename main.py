import os
import sys
import pygame

pygame.init()

#Display size - 600 x 800 should do for now
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Lunar Lander")

clock = pygame.time.Clock()

running = True
while running:
    # boilerplate for exit causing game to stop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # window background fill
    screen.fill("black")

    # TODO
        # Draw lander
        
        # Draw mountains

        # Lander movement

        # Allow for lunar lander to go past screen borders (extend map through wraparound)

        # Implement lander collision

        # Implment score & respawn



    # TODO Look up how this works
    pygame.display.flip()

    # FPS
    clock.tick(60)

pygame.quit()