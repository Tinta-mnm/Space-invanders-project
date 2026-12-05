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
              
