import pygame
import time

import node_drawer

# pygame setup
pygame.init()
screen = pygame.display.set_mode((820, 640))
clock = pygame.time.Clock()
running = True
screen.fill("white")

#variables
posx = 160
posy = 160
#node = node_drawer

node = node_drawer.node
node.screen_node=screen


while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("white")

    # RENDER YOUR GAME HERE
    #
    #
     

    node.draw(50,60,0.8,"no")
    node.draw(90,60,0.8,"yes")
    node.draw(130,60,0.6,"no")
    node.draw(170,60,0.2,"yes")


    #
    # 
    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()