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

# Player - MUTINTA
PLAYER_W = 24
PLAYER_H = 163
PLAYER_SPEED = 4
PLAYER_Y = SCREEN_HEIGHT - 48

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

# Draw ALIENS 




def draw_alien(surface, x, y, alien_type):
    patterns = [
        [
            [0,0,1,0,0,0,0,1,0,0],
            [0,0,0,1,0,0,1,0,0,0],
            [0,0,1,1,1,1,1,1,0,0],
            [0,1,1,0,1,1,0,1,1,0],
            [1,1,1,1,1,1,1,1,1,1],
            [1,0,1,1,1,1,1,1,0,1],
            [1,0,1,0,0,0,0,1,0,1],
            [0,0,0,1,1,1,1,0,0,0],
        ],
        [
            [0,1,0,0,0,0,0,0,1,0],
            [0,0,1,0,0,0,0,1,0,0],
            [0,0,1,1,1,1,1,1,0,0],
            [0,1,1,0,1,1,0,1,1,0],
            [1,1,1,1,1,1,1,1,1,1],
            [1,0,1,1,1,1,1,1,0,1],
            [0,0,0,1,0,0,1,0,0,0],
            [0,0,1,0,0,0,0,1,0,0],
        ],
        [
            [0,0,0,1,1,1,1,0,0,0],
            [0,1,1,1,1,1,1,1,1,0],
            [1,1,1,0,1,1,0,1,1,1],
            [1,1,1,1,1,1,1,1,1,1],
            [0,1,1,1,1,1,1,1,1,0],
            [0,0,1,0,0,0,0,1,0,0],
            [0,1,0,0,0,0,0,0,1,0],
            [1,0,0,0,0,0,0,0,0,1],
        ]
    ]
    pattern = patterns[alien_type]
    color = ALIEN_TYPES[alien_type]["color"]
    scale = 2.4  # bigger aliens
    for row_idx, row in enumerate(pattern):
        for col_idx, pixel in enumerate(row):
            if pixel:
                pygame.draw.rect(surface, color,
                    (x + col_idx * scale, y + row_idx * scale, 3, 3))

# DRAW PLAYER -MUTINTA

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



# Create Game Objects



enemies = []
enemy_direction = 1
formation_x = 60
formation_y = 80
for row_idx in range(3):
    for col in range(10):
        enemies.append({
            "rect": pygame.Rect(formation_x + col*48, formation_y + row_idx*45, ENEMY_W, ENEMY_H),
            "type": row_idx,
            "alive": True
        })




player_x = SCREEN_WIDTH//2 - PLAYER_W//2

player_bullets = []
enemy_bullets = []
game_over = False
game_won = False
invulnerable = False
respawn_timer = 0
frame_counter = 0  # For timing alien movement
clock = pygame.time.Clock()




# Helper Functions


def get_enemy_speed():
    alive = sum(1 for e in enemies if e["alive"])
    if alive == 0:
        return BASE_ENEMY_SPEED * 3
    return BASE_ENEMY_SPEED * (1 + (30 - alive)*0.04)





# Main Game Loop

while True:
    screen.fill(BLACK)
    clock.tick(FPS)
    frame_counter += 1




    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and (game_over or game_won):
                reset_game()
            if event.key == pygame.K_SPACE and not game_over and not game_won:
                if len(player_bullets) < MAX_PLAYER_BULLETS:
                    bx = player_x + PLAYER_W//2 - BULLET_W//2
                    player_bullets.append(pygame.Rect(bx, PLAYER_Y - 2, BULLET_W, BULLET_H))





    # RESPAWN INVULNERABILITY
    if invulnerable:
        respawn_timer += 1
        if respawn_timer > FPS*2:
            invulnerable = False






    # UPDATE BULLETS
    for b in player_bullets[:]:
        b.y += PLAYER_BULLET_SPEED
        if b.y < 0:
            player_bullets.remove(b)
    for b in enemy_bullets[:]:
        b.y += ENEMY_BULLET_SPEED
        if b.y > SCREEN_HEIGHT:
            enemy_bullets.remove(b)




    # MOVE ENEMIES — Every 5 frames (5 blinks) + Side to Side 
    alive_enemies = [e for e in enemies if e["alive"]]
    speed = get_enemy_speed()
    move_down = False




    if frame_counter % MOVE_INTERVAL == 0:  # Move every 5 frames
        for e in alive_enemies:
            e["rect"].x += int(speed * enemy_direction)
            if e["rect"].right >= SCREEN_WIDTH - 20 or e["rect"].left <= 20:
                move_down = True




        if move_down:
            enemy_direction *= -1
            for e in enemies:
                if e["alive"]:
                    e["rect"].y += ENEMY_DROP
                    if e["rect"].bottom >= BARRIER_Y - 10:
                        game_over = True




    # ENEMIES FIRE RANDOMLY
    if alive_enemies and random.randint(0, max(50, 100 - len(alive_enemies)*2)) == 0:
        shooter = random.choice(alive_enemies)
        bx = shooter["rect"].centerx - BULLET_W//2
        enemy_bullets.append(pygame.Rect(bx, shooter["rect"].bottom, BULLET_W, BULLET_H))




    # COLLISIONS: Player Bullets vs Enemies = MUTINTA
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






    # Enemies — BIGGER
    for e in enemies:
        if e["alive"]:
            draw_alien(screen, e["rect"].x, e["rect"].y, e["type"])




    # Bullets
    for b in player_bullets:
        pygame.draw.rect(screen, WHITE, b)
    for b in enemy_bullets:
        pygame.draw.rect(screen, RED, b)




    pygame.display.flip()




