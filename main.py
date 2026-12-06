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
#colours
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
ORANGE = (255, 165, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 255, 0)

clock = pygame.time.Clock()
FPS = 60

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


#functions
def create_aliens():
    aliens = []
    start_x = 80
    start_y = 50
    spacing_x = 55
    spacing_y = 45

    for row in range(5):
        for col in range(11):
            x = start_x + col * spacing_x
            y = start_y + row * spacing_y

            if row == 0:
                alien_type = 3
            elif row in (1, 2):
                alien_type = 2
            else:
                alien_type = 1

            aliens.append(Alien(x, y, alien_type))
    return aliens


def update_aliens(aliens):
    # Move all aliens first
    for alien in aliens:
        if alien.alive:
            alien.x += alien.speed * alien.direction
            alien.rect.x = int(alien.x)

    # Check if any alien hit the edge
    hit_edge = False
    for alien in aliens:
        if alien.alive:
            if alien.rect.right >= SCREEN_WIDTH - 10 or alien.rect.left <= 10:
                hit_edge = True
                break

    # If hit edge → drop down + reverse direction for ALL aliens
    if hit_edge:
        for alien in aliens:
            if alien.alive:
                alien.direction *= -1
                alien.y += 15               # drop one line
                alien.rect.y = alien.y

    # Increase speed as aliens die
    alive_count = sum(1 for a in aliens if a.alive)
    new_speed = 1 + (55 - alive_count) * 0.08
    for alien in aliens:
        alien.speed = new_speed


def alien_shoot(aliens, enemy_lasers):
    if random.random() < 0.018:
        alive = [a for a in aliens if a.alive]
        if alive:
            shooter = random.choice(alive)
            laser = Laser(shooter.rect.centerx, shooter.rect.bottom, speed=5, is_enemy=True, colour=RED)
            enemy_lasers.append(laser)


#game setuo
aliens = create_aliens()
enemy_lasers = []
player_bullets = []          

#main looop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #updates
    update_aliens(aliens)
    alien_shoot(aliens, enemy_lasers)

    # Update enemy lasers
    for laser in enemy_lasers[:]:
        laser.update()
        if not laser.active:
            enemy_lasers.remove(laser)

    # Update player bullets
    for bullet in player_bullets[:]:
        bullet.update()
        if not bullet.active:
            player_bullets.remove(bullet)

    #collision when the alien is hit by the player bullet making the alien disappear and the bullet disappear as well
    for bullet in player_bullets[:]:
        for alien in aliens:
            if alien.alive and bullet.active and bullet.rect.colliderect(alien.rect):
                alien.alive = False
                bullet.active = False
                break

    #game ends when alien hits barriers (player looses)
    for alien in aliens:
        if alien.alive and alien.rect.bottom >= 450:
            print("Aliens reached the barriers! Game Over")
            running = False
            break

    #drawring the screen with the different elements
    screen.fill(BLACK)

    for alien in aliens:
        alien.draw(screen)

    for laser in enemy_lasers:
        laser.draw(screen)

    for bullet in player_bullets:
        bullet.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()

