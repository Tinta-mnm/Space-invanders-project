## imports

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

##classes 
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
        ##checking if the alien is alive or not to continue moving the alien
    
    def update(self):
        ##updates the aliens location
        if not self.alive:
            return
        self.x += self.speed * self.direction
        self.rect.x = self.x
     
    
    
    def draw(self,surface):
        ##draws the alien on the screen if it is alive
        if self.alive:
            surface.blit(self.image, (self.x, self.y))
    
    
    def drop_down(self):
        ##for when it hits a wall it will drop down and change direction
        self.y += 20
        self.rect.y = self.y
        self.direction *= -1


class Laser:
    ##laser class for aliens
    def __init__(self, x, y, speed, is_enemy=False, colour=(255, 0, 255)):
        self.x = x
        self.y = y
        self.speed = speed
        self.is_enemy = is_enemy
        self.active = True

        self.image = pygame.Surface((5, 20))
        self.image.fill(colour)
        self.rect = self.image.get_rect(center=(self.x, self.y))


##def functions to call on in the main loop






## main loop
while True:
    ##the screen settings
    screen.fill(Black)


    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    
