# ARI: responsible for the score, high score, game over / win screen,and reset
# This is a draft, each piece to paste into main.py
import leaderboard
#Variables, what the game starts with
score = 0
hi_score = leaderboard.get_hi_score()
hi_at_start = hi_score    
score_saved = False
game_over_timer = 0

game_over = False
game_won = False

#Creating the scoring system

def get_points(alien_type):
    if alien_type == 0:         #octopus = 10
        return 10
    elif alien_type == 1:       #crab = 20
        return 20
    elif alien_type == 2:       #squid = 30
        return 30
    else:
        return 0

#When the player shoots down an alien this will add the appropriate amount to the score, add this to game loop
score += ALIEN_TYPES[e["type"]]["points"]
hi_score = max(hi_score, score)
#if score exeeds current high score, then it'll update 
if score > hi_score:
    hi_score = score


#Function to reset the game so player can reset after  winning or losing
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

#Win check (add to main loop)
if not alive_enemies:
    game_won = True

#Display for game over or winning the game (and score)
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


#Font that'll appear on screen
font_sm = pygame.font.Font(None, 28)
font_sc = pygame.font.Font(None, 32)

#display SCORE and HI-SCORE on screen 
screen.blit(font_sm.render("SCORE<1>", True, CYAN), (40, 12))
screen.blit(font_sc.render(f"{score:06d}", True, WHITE), (40, 36))
screen.blit(font_sm.render("HI-SCORE", True, WHITE), (SCREEN_WIDTH//2 - 60, 12))
screen.blit(font_sc.render(f"{hi_score:06d}", True, WHITE), (SCREEN_WIDTH//2 - 60, 36))
