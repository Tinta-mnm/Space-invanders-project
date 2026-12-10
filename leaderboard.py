import pygame
#leaderboard - ARI
#reads highest score -- first line
def get_hi_score() -> int:
    file = open("leaderboard.txt", "r")
    lines = file.readlines()
    file.close()
    return int(lines[0])
#reads top five scores and appends them to a list
def get_top_five() -> list:
    file = open("leaderboard.txt", "r")
    lines = file.readlines()
    file.close()
    scores = []
    for line in lines:
        scores.append(int(line))
    return scores
#reads the saved scores and current score
def update_leaderboard(score) -> None:
    file = open("leaderboard.txt", "r") 
    lines = file.readlines()
    file.close()
#assigning names to lines 
    first = int(lines[0])
    second = int(lines[1])
    third = int(lines[2])
    forth = int(lines[3])
    fifth = int(lines[4])

#if the new score beats any from the top 5 recorded scores itll replace it and reoganise itself from highest to lowest
    if score > first:
        fifth = forth
        forth = third
        third = second
        second = first
        first = score
    elif score > second:
        fifth = forth
        forth = third
        third = second
        second = score
    elif score > third:
        fifth = forth
        forth = third
        third = score
    elif score > forth:
        fifth = forth
        forth = score
    elif score > fifth:
        fifth = score

    # saving updated scores in the leaderboard.txt
    file = open("leaderboard.txt", "w")
    file.write(str(first) + "\n")
    file.write(str(second) + "\n")
    file.write(str(third) + "\n")
    file.write(str(forth) + "\n")
    file.write(str(fifth) + "\n")
    file.close()

#got the leaderboard working so the leaderboard shows top five on gameover screen
def showleaderboard(screen, top_scores):        
    font = pygame.font.Font(None, 28)
    title = font.render("TOP 5", True, (255, 255, 255))
    screen.blit(title, title.get_rect(center=(384, 100)))
    y = 130
    place = 1
    for s in top_scores:
        line = font.render(str(place) + ".  " + str(s), True, (255, 255, 255))
        screen.blit(line, line.get_rect(center=(384, y)))
        y += 28
        place += 1
