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

 ##  colours 
White = (255, 255, 255)
Black = (0, 0, 0)
Green = (0, 255, 0)
Red = (255, 0, 0)


clock = pygame.time.Clock()

#alien clas
class Alien:
    def __init__(self, x, y, alien_type):
        self.x = x
        self.y = y
        self.alien_type = alien_type
        self.speed = 1
        self.direction = 1
        self.alive = True

        if alien_type == 1:  # Octopus
            self.pattern = [
                [0,0,1,0,0,0,0,1,0,0],
                [0,0,0,1,0,0,1,0,0,0],
                [0,0,1,1,1,1,1,1,0,0],
                [0,1,1,0,1,1,0,1,1,0],
                [1,1,1,1,1,1,1,1,1,1],
                [1,0,1,1,1,1,1,1,0,1],
                [1,0,1,0,0,0,0,1,0,1],
                [0,0,0,1,1,0,0,0,0,0]
            ]
            self.colour = RED
        elif alien_type == 2:  # Crab
            self.pattern = [
                [0,1,0,0,0,0,0,0,1,0],
                [1,1,1,0,0,0,0,1,1,1],
                [1,1,1,1,1,1,1,1,1,1],
                [1,1,0,1,1,1,1,0,1,1],
                [0,0,1,1,1,1,1,1,0,0],
                [0,1,1,0,0,0,0,1,1,0],
                [1,1,0,0,0,0,0,0,1,1]
            ]
            self.colour = ORANGE
        else:  # Squid
            self.pattern = [
                [0,0,0,1,1,1,1,0,0,0],
                [0,0,1,1,1,1,1,1,0,0],
                [0,1,1,0,1,1,0,1,1,0],
                [1,1,1,1,1,1,1,1,1,1],
                [0,0,1,1,0,0,1,1,0,0],
                [0,1,1,0,1,1,0,1,1,0],
                [1,0,0,0,1,1,0,0,0,1]
            ]
            self.colour = YELLOW

        # Create pixel image
        pixel_size = 4
        height = len(self.pattern)
        width = len(self.pattern[0])
        self.image = pygame.Surface((width * pixel_size, height * pixel_size), pygame.SRCALPHA)

        for row in range(height):
            for col in range(width):
                if self.pattern[row][col] == 1:
                    pygame.draw.rect(self.image, self.colour,
                                     (col * pixel_size, row * pixel_size, pixel_size, pixel_size))

        self.rect = self.image.get_rect(topleft=(self.x, self.y))

    def update(self):
        if not self.alive:
            return
        self.x += self.speed * self.direction
        self.rect.x = int(self.x)

    def draw(self, surface):
        if self.alive:
            surface.blit(self.image, self.rect)

    def drop_down(self):
        self.y += 5
        self.rect.y = self.y
        self.direction *= -1
#laser class
class Laser:
    def __init__(self, x, y, speed, is_enemy=False, colour=RED):
        self.x = x
        self.y = y
        self.speed = speed
        self.is_enemy = is_enemy
        self.active = True

        self.image = pygame.Surface((4, 12))
        self.image.fill(colour)
        self.rect = self.image.get_rect(center=(x, y))

    def update(self):
        if not self.active:
            return
        self.y += self.speed
        self.rect.y = int(self.y)

        if self.y < -20 or self.y > SCREEN_HEIGHT + 20:
            self.active = False

    def draw(self, surface):
        if self.active:
            surface.blit(self.image, self.rect)






def spawn_aliens():
    start_x = 80
    start_y = 50
    spacing_x = 55
    spacing_y = 45

    ##spawns the aliens in a grid formation
    for i in range(5):
        for j in range(11):
            ##calculates the position of each alien based on its row and column in the grid x
            ##i = row, j = column
            x = start_x + j * spacing_x
            y = start_y + i * spacing_y

            ## assigning rows
            if i == 0:
                alien_type = 1

            ##top row is octopus
            elif i in [1, 2]:
                alien_type = 2

            ##middle row is crab,
            else:
                 alien_type = 3
            ## bottom row is squid
            alien = alien(x, y, alien_type)
            aliens.append(alien)
    return aliens
aliens = spawn_aliens()

def update_aliens(aliens):
    hit_edge = False
    for alien in aliens:
        if not alien.alive:
            continue
        if alien.rect.left <= 20 or alien.rect.right >= Screen_width - 20:
            hit_edge = True
            break

    for alien in aliens:
        if hit_edge:
            alien.drop_down()
        else:
            alien.update()

    alive_count = sum(1 for alien in aliens if alien.alive)
    base_speed = 1
    new_speed = base_speed + (55 - alive_count) * 0.1
    for alien in aliens:
        alien.speed = new_speed

    if alive_count == 0:
        print("All aliens have been destroyed!")
        pygame.quit()
        sys.exit()
    
aliens = []
player_lasers = []
enemy_lasers = []

for i in range(5):
   alien = alien(100 + i * 100, 50, 1)
   aliens.append(alien)

while True:
    ##event loop to run game
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()


        update_aliens(aliens)
        update_lasers(player_lasers, enemy_lasers)

        for laser in player_lasers:
            laser.update()
            if laser.active:
                player_lasers.remove(laser)
        
        for laser in enemy_lasers:
            laser.update()
            if laser.active:
                enemy_lasers.remove(laser)

        for laser in player_lasers:
            for alien in aliens:
                if alien.alive and laser.rect.colliderect(alien.rect):
                    alien.alive = False
                    laser.active = False
                    break

    screen.fill(Black)

    for alien in aliens:
        alien.draw(screen)

    for laser in player_lasers:
        laser.draw(screen)

    for laser in enemy_lasers:
        laser.draw(screen)

        pygame.display.flip()



    pygame.display.update()
    clock.tick(60)
pygame.quit()
sys.exit()
