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
    def __init__(self, x, y, speed, is_enemy=False, colour=(255, 0, 255)):
        self.x = x
        self.y = y
        self.speed = speed
        self.is_enemy = is_enemy
        self.active = True

        self.image = pygame.Surface((5, 20))
        self.image.fill(colour)
        self.rect = self.image.get_rect(center=(self.x, self.y))
    
    def alien_shoot(aliens, enemy_lasers):
        if random.random() < 0.02:
            shooter = random.choice(shooter)
            laser = laser(
                shooter.x + shooter.width // 2,
                shooter.y + shooter.height,
                speed = 5,
                is_enemy=True,
                color=(255, 0, 0)
            )
            enemy_lasers.append(laser)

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
