import pygame
import random
import math
pygame.init()

##screen settings
Screen_width = 800
Screen_height = 600  
screen = pygame.display.set_mode(Screen_width, Screen_height)
pygame.display.set_caption("Space Invaders")

##boundrys
boundary = 800, 600
boarder = 15
screen = pygame.display.set_mode(boundary)

# PLAYER
PLAYER_W = 24
PLAYER_H = 16
PLAYER_SPEED = 4
PLAYER_Y = 


class alien:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.alien_type = alien_type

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
    

    

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))

    def move(self, dx, dy):
        self.x += dx
        self.y += dy
        self.rect.topleft = (self.x, self.y)
    def Alien_Move(self, dx, dy):
        self.x += dx
        self.y += dy
        self.rect.topleft = (self.x, self.y)

        if Alien >= boundary or Alien <= boarder:

            
            self.move(0, 10)
            self.dx *= -1
    self.move(random.randint(-9, 9), random.randint(-9, 9))

##def functions to call on in the main loop






## main loop
while True:
    ##the screen settings
    screen.fill(Black)


    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    



