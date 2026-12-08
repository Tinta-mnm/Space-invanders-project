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
)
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
PLAYER_H = 16
PLAYER_SPEED = 4
PLAYER_Y = SCREEN_HEIGHT - 48

# Bullets
BULLET_W = 2
BULLET_H = 10
PLAYER_BULLET_SPEED = -7
ENEMY_BULLET_SPEED = 4
MAX_PLAYER_BULLETS = 25

# Enemies- RYHNN
ENEMY_W = 24  # was 16
ENEMY_H = 24  # was 16
BASE_ENEMY_SPEED = 1.2  # was 0.4 — much faster!
ENEMY_DROP = 15
MOVE_INTERVAL = 5  # moves every 5 frames = "5 blinks"


#Maya - Barriers

NUM_BARRIERS= 4
BLOCK_SIZE= 4
BARRIER_HITS = 4

# Alien Types - ARI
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

# Barriers - MAYA
class Barrier:
    def __init__(self, base_x, base_y):
        self.x = base_x
        self.y = base_y
        self.grid = {}
        shape = [
            "    ####    ",
            "   ########   ",
            "  ##########  ",
            "  ###    ###  ",
            "  ###    ###  ",
        ]
        for row_idx, row in enumerate(shape):
            for col_idx, ch in enumerate(row):
                if ch == '#':
                    self.grid[(col_idx, row_idx)] = {"hp": BARRIER_HITS, "active": True}

    def check_hit(self, rect):
        for (bx, by), block in self.grid.items():
            if not block["active"]:
                continue
            block_rect = pygame.Rect(self.x + bx*BLOCK_SIZE, self.y + by*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
            if rect.colliderect(block_rect):
                block["hp"] -= 1
                if block["hp"] <= 0:
                    block["active"] = False
                return True
        return False

    def draw(self, surface):
        for (bx, by), block in self.grid.items():
            if block["active"]:
                if block["hp"] >= 3:
                    c = GREEN
                elif block["hp"] == 2:
                    c = DARK_GREEN
                else:
                    c = DARKER_GREEN
                pygame.draw.rect(surface, c, (self.x + bx*BLOCK_SIZE, self.y + by*BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE))


# Create Game Objects - Maya (Barriers)

barriers = []
BARRIER_Y = PLAYER_Y - 60
spacing = SCREEN_WIDTH // (NUM_BARRIERS + 1)
for i in range(NUM_BARRIERS):
    barriers.append(Barrier(spacing*(i+1) - 24, BARRIER_Y))


#RYHNN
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


# Game State
# SCORES - ARI
player_x = SCREEN_WIDTH//2 - PLAYER_W//2
lives = 3
score = 0
hi_score = leaderboard.get_hi_score()
hi_at_start = hi_score
score_saved = False
game_over_timer = 0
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

# ARI
def reset_game():
    global enemies, barriers, player_bullets, enemy_bullets, player_x
    global score, lives, game_over, game_won, enemy_direction
    global invulnerable, respawn_timer, frame_counter
    global hi_at_start, score_saved, game_over_timer
    enemies.clear()
    for row_idx in range(3):
        for col in range(10):
            enemies.append({
                "rect": pygame.Rect(formation_x + col*48, formation_y + row_idx*45, ENEMY_W, ENEMY_H),
                "type": row_idx,
                "alive": True
            })
    barriers.clear()
    for i in range(NUM_BARRIERS):
        barriers.append(Barrier(spacing*(i+1) - 24, BARRIER_Y))
    player_bullets.clear()
    enemy_bullets.clear()
    player_x = SCREEN_WIDTH//2 - PLAYER_W//2
    score = 0
    lives = 3
    game_over = False
    game_won = False
    enemy_direction = 1
    invulnerable = False
    respawn_timer = 0
    frame_counter = 0
    hi_at_start = hi_score
    score_saved = False
    game_over_timer = 0

# Main Game Loop
# RYHNN
while True:
    screen.blit(background, (0,0))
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



#  GAME OVER / WIN SCREEN - ARI
    if game_over or game_won:
        if not score_saved:
            leaderboard.update_leaderboard(score)
            hi_score = leaderboard.get_hi_score()
            score_saved = True
        game_over_timer += 1 
        font_big = pygame.font.Font(None, 56)
        font_sm = pygame.font.Font(None, 32)
        msg = "GAME OVER" if game_over else "YOU WIN!"
        text = font_big.render(msg, True, RED if game_over else GREEN)
        restart = font_sm.render("Press R to Restart", True, WHITE)
        screen.blit(text, text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)))
        screen.blit(restart, restart.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 60)))

        final = font_sm.render(f"Score: {score}", True, WHITE)
        screen.blit(final, final.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 100)))
        if score > hi_at_start:
            new_hi = font_sm.render("NEW HIGH SCORE!", True, YELLOW)
            screen.blit(new_hi, new_hi.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 140)))

        pygame.display.flip()
        continue


    # RESPAWN INVULNERABILITY - ARI
    if invulnerable:
        respawn_timer += 1
        if respawn_timer > FPS*2:
            invulnerable = False

        # PLAYER MOVEMENT - MUTINTA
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

    # MOVE ENEMIES — Every 5 frames (5 blinks) + Side to Side - RHYNN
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
                score += ALIEN_TYPES[e["type"]]["points"] #Ari
                hi_score = max(hi_score, score)            
                hit = True
                break
        if hit:
            continue
        for barrier in barriers:
            if barrier.check_hit(pb):
                player_bullets.remove(pb)
                break

    # COLLISIONS: Enemy Bullets vs Player & Barriers -  MUTINTA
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


   # WIN CHECK - ARI
    if not alive_enemies:
        game_won = True


    # DRAW EVERYTHING
    font_sm = pygame.font.Font(None, 28)
    font_sc = pygame.font.Font(None, 32)
    screen.blit(font_sm.render("SCORE<1>", True, CYAN), (40, 12))
    screen.blit(font_sc.render(f"{score:06d}", True, WHITE), (40, 36))
    screen.blit(font_sm.render("HI-SCORE", True, WHITE), (SCREEN_WIDTH//2 - 60, 12))
    screen.blit(font_sc.render(f"{hi_score:06d}", True, WHITE), (SCREEN_WIDTH//2 - 60, 36))
    screen.blit(font_sm.render("SCORE<2>", True, YELLOW), (SCREEN_WIDTH - 160, 12))
    screen.blit(font_sc.render("000000", True, WHITE), (SCREEN_WIDTH - 160, 36))
    pygame.draw.line(screen, RED, (0, SCREEN_HEIGHT - 24), (SCREEN_WIDTH, SCREEN_HEIGHT - 24), 2)
    screen.blit(font_sm.render(f"{lives}", True, WHITE), (30, SCREEN_HEIGHT - 30))
    
# Maya - Barriers
    for b in barriers:
        b.draw(screen)

    # Enemies — BIGGER
    for e in enemies:
        if e["alive"]:
            draw_alien(screen, e["rect"].x, e["rect"].y, e["type"])

    # Player - MUTINTA
    if not invulnerable or respawn_timer % 10 < 5:
        draw_player(screen, player_x, PLAYER_Y)

    # Bullets
    for b in player_bullets:
        pygame.draw.rect(screen, WHITE, b)
    for b in enemy_bullets:
        pygame.draw.rect(screen, RED, b)

    pygame.display.flip()
