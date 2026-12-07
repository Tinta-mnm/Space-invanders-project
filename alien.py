import pygame # RYHNN
import random
import sys




pygame.init()




# Screen Settings-
SCREEN_WIDTH = 768
SCREEN_HEIGHT = 576
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("SPACE INVADERS")




# Colours




BLACK       = (0, 0, 0)
GREEN       = (0, 255, 0)
DARK_GREEN  = (0, 160, 0)
DARKER_GREEN= (0, 100, 0)    
RED         = (255, 0, 0)
DARK_RED    = (160, 0, 0)
DARKER_RED  = (100, 0, 0)
YELLOW      = (255, 255, 0)
CYAN        = (0, 255, 255)
WHITE       = (255, 255, 255)








# Game Constants
FPS = 60






# Bullets
BULLET_W = 2
BULLET_H = 10
PLAYER_BULLET_SPEED = -7
ENEMY_BULLET_SPEED = 4
MAX_PLAYER_BULLETS = 25




# Enemies
ENEMY_W = 24  # was 16
ENEMY_H = 24  # was 16
BASE_ENEMY_SPEED = 1.2  # was 0.4 — much faster!
ENEMY_DROP = 15
MOVE_INTERVAL = 5  # moves every 5 frames = "5 blinks"





# Alien Types
ALIEN_TYPES = [
    {"color": GREEN,   "points": 30},
    {"color": YELLOW,  "points": 20},
    {"color": RED,     "points": 10},
]
