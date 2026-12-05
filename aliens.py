import pygame
import sys
import random
import math

pygame.init()
##screen settings
Screen_width = 800
Screen_height = 600  
screen = pygame.display.set_mode(Screen_width, Screen_height)
pygame.display.set_caption("Space Invaders")


class alien:
    ## the different alien types
    def __init__(self, x, y, alien_type):
        self.x = x
        self.y = y
        self.alien_type = alien_type

        ## it will change the speeds as the code progresses
        self.speed = 1
        self.direction = 1
        self.alive = True

        if alien_type == 1:
            self.image = pygame.image.load("alien1.png").convert_alpha()
            ##octopus(large)
        elif alien_type == 2:
            self.image = pygame.image.load("alien2.png").convert_alpha()    
            ##crab(medium)
        elif alien_type == 3:
            self.image = pygame.image.load("alien3.png").convert_alpha()
            ##squid(small)
        ## creating a collision box for the alien
        self.rect = self.image.get_rect(topleft=(self.x, self.y))
    
