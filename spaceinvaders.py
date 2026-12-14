import pygame # RYHNN
import random
import sys
import leaderboard
import os

pygame.init()

# Screen Settings-
SCREEN_WIDTH = 768
SCREEN_HEIGHT = 576
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("SPACE INVADERS")

# Background Image - MUTINTA
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

background = None

for extension in ["png", "jpg", "jpeg"]:
    image_path = os.path.join(
        BASE_DIR, f"christmasbackground.{extension}"
    )

    if os.path.exists(image_path):
        background = pygame.image.load(image_path)
        break

if background is None:
    raise FileNotFoundError("Background image is missing!")

background = pygame.transform.scale(
    background, (SCREEN_WIDTH, SCREEN_HEIGHT)


# Player
PLAYER_W = 24
PLAYER_H = 16
PLAYER_SPEED = 4
PLAYER_Y = SCREEN_HEIGHT - 48

# Bullets
BULLET_W = 2
BULLET_H = 10
PLAYER_BULLET_SPEED = -7
ENEMY_BULLET_SPEED = 4
MAX_PLAYER_BULLETS = 25   

# Player definitions 
def draw_player(surface, x, y):
    pattern = [
        [0,0,0,0,1,0,0,0,0],
        [0,0,0,1,1,1,0,0,0],
        [0,1,1,1,1,1,1,1,0],
        [1,1,1,1,1,1,1,1,1],
    ]
    for row_idx, row in enumerate(pattern):
        for col_idx, pixel in enumerate(row):
            if pixel:
                pygame.draw.rect(surface, CYAN, (x + col_idx*2.6, y + row_idx*3, 3, 3))

   # === PLAYER MOVEMENT ===
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= PLAYER_SPEED
    if keys[pygame.K_RIGHT] and player_x < SCREEN_WIDTH - PLAYER_W:
        player_x += PLAYER_SPEED

    
    # UPDATE BULLETS
    for b in player_bullets[:]:
        b.y += PLAYER_BULLET_SPEED
        if b.y < 0:
            player_bullets.remove(b)
    for b in enemy_bullets[:]:
        b.y += ENEMY_BULLET_SPEED
        if b.y > SCREEN_HEIGHT:
            enemy_bullets.remove(b)
              
# COLLISIONS: Player Bullets vs Enemies 
    for pb in player_bullets[:]:
        hit = False
        for e in enemies:
            if e["alive"] and pb.colliderect(e["rect"]):
                e["alive"] = False
                player_bullets.remove(pb)
                score += ALIEN_TYPES[e["type"]]["points"]
                hi_score = max(hi_score, score)
                hit = True
                break
        if hit:
            continue
        for barrier in barriers:
            if barrier.check_hit(pb):
                player_bullets.remove(pb)
                break


    # COLLISIONS: Enemy Bullets vs Player & Barriers 
    player_rect = pygame.Rect(player_x, PLAYER_Y, PLAYER_W, PLAYER_H)
    for eb in enemy_bullets[:]:
        if not invulnerable and eb.colliderect(player_rect):
            enemy_bullets.remove(eb)
            lives -= 1
            if lives <= 0:
                game_over = True
            else:
                invulnerable = True
                respawn_timer = 0
            break
        for barrier in barriers:
            if barrier.check_hit(eb):
                enemy_bullets.remove(eb)
                break

 # Player respwan - MUTINTA
    if not invulnerable or respawn_timer % 10 < 5:
        draw_player(screen, player_x, PLAYER_Y)

pygame.display.flip()
