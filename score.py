## ARI: responsible for the score, high score, game over / win screen,and reset
## This is a draft, each piece to paste into main.py
import leaderboard #4
#Variables, for the game to start with

# Alien Types - ARI #70
ALIEN_TYPES = [
    {"color": GREEN,   "points": 30},   #squid 
    {"color": YELLOW,  "points": 20},   #crab
    {"color": RED,     "points": 10},   #octopus
]

NUM_BARRIERS = len(barriers) #variable to count barriers #206

# SCORES - ARI      #221
player_x = SCREEN_WIDTH//2 - PLAYER_W//2
lives = 3
score = 0
hi_score = leaderboard.get_hi_score()
hi_at_start = hi_score
score_saved = False
top_scores = []
game_over_timer = 0
player_bullets = []
enemy_bullets = []
game_over = False
game_won = False
invulnerable = False
respawn_timer = 0
frame_counter = 0  # For timing alien movement
clock = pygame.time.Clock()

#Creating the scoring system 
# ARI       #249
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

   """for i in range(NUM_BARRIERS):        
        barriers.append(Barriers(spacing*(i+1) - 24, BARRIER_Y))"""
    for barrier in barriers: # clear up loop
        del barrier
    barriers.clear()
    barrier1 = Barriers(64,BARRIER_Y)
    barrier2 = Barriers(244,BARRIER_Y)
    barrier3 = Barriers(424,BARRIER_Y)
    barrier4 = Barriers(604,BARRIER_Y)

    barriers = [barrier1, barrier2, barrier3, barrier4]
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

#  GAME OVER / WIN SCREEN - ARI #311
    if game_over or game_won:
        if not score_saved:
            leaderboard.update_leaderboard(score)
            get_score = getattr(leaderboard, 'get_hi_score')
            hi_score = get_score()
            get_scores = getattr(leaderboard, 'get_top_five')
            top_scores = get_scores() 
            score_saved = True
        game_over_timer += 1 
        font_big = pygame.font.Font(None, 56)
        font_sm = pygame.font.Font(None, 32)
        msg = "GAME OVER" if game_over else "YOU WIN!"
        if game_over:
            txt_color = RED
        else:
            txt_color = GREEN
        text = font_big.render(msg, True, txt_color)
        restart = font_sm.render("Press R to Restart", True, WHITE)
        screen.blit(text, text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)))
        screen.blit(restart, restart.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 60)))

        final = font_sm.render(f"Score: {score}", True, WHITE)
        screen.blit(final, final.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 100)))
        if score > hi_at_start:
            new_hi = font_sm.render("NEW HIGH SCORE!", True, YELLOW)
            screen.blit(new_hi, new_hi.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 140)))

        leaderboard.showleaderboard(screen, top_scores)
        
        pygame.display.flip()
        continue


    # RESPAWN INVULNERABILITY - ARI #345
    if invulnerable:
        respawn_timer += 1
        if respawn_timer > FPS /2: # temp decrease
            invulnerable = False

#When the player shoots down an alien this will add the appropriate amount to the score, add this to game loop
score += ALIEN_TYPES[e["type"]]["points"] #mine in Mayas section    #403
hi_score = max(hi_score, score)  

#Win check (add to main loop)   #432
if not alive_enemies:
    game_won = True


#Font that'll appear on screen      #437
font_sm = pygame.font.Font(None, 28)
font_sc = pygame.font.Font(None, 32)
#display SCORE and HI-SCORE on screen 
screen.blit(font_sm.render("SCORE<1>", True, CYAN), (40, 12))
screen.blit(font_sc.render(f"{score:06d}", True, WHITE), (40, 36))
screen.blit(font_sm.render("HI-SCORE", True, WHITE), (SCREEN_WIDTH//2 - 60, 12))
screen.blit(font_sc.render(f"{hi_score:06d}", True, WHITE), (SCREEN_WIDTH//2 - 60, 36))
screen.blit(font_sm.render("SCORE<2>", True, YELLOW), (SCREEN_WIDTH - 160, 12))
screen.blit(font_sc.render("000000", True, WHITE), (SCREEN_WIDTH - 160, 36))
pygame.draw.line(screen, RED, (0, SCREEN_HEIGHT - 24), (SCREEN_WIDTH, SCREEN_HEIGHT - 24), 2)
screen.blit(font_sm.render(f"{lives}", True, WHITE), (30, SCREEN_HEIGHT - 30))
