import pygame
import time

class node:

    screen_node = None

    def draw(x,y,fill,lit):

        #def __init__(surface)
            #screen_node=surface
        cgray = 255*(1-fill)

        radius = 10
        pygame.draw.rect(node.screen_node, (cgray,cgray,cgray), [(x, y + (radius-fill*radius)*2 ),(radius, radius*fill*2)])
        if lit == "yes":
            pygame.draw.rect(node.screen_node, "blue", [(x+radius+1, y),(radius-1, radius*2)])
        pygame.draw.circle(node.screen_node, "black", (x+radius,y+radius), radius, 1)
        pygame.draw.circle(node.screen_node, "white", (x+radius,y+radius), radius*1.5, int(radius*.5))   


    #pygame.draw.rect(screen_node, "green", [(150,150),(10,20)])    
    #pygame.draw.circle(screen_node, "black", (160,160), 10, 1)
    #pygame.draw.circle(screen_node, "gray", (160,160), 15, 5)   