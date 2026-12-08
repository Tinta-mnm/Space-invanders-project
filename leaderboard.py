#leaderboard - ARI
def get_hi_score(): #get highscore
    file = open("leaderboard.txt", "r")
    lines = file.readlines()
    file.close()
    return int(lines[0])

def get_hi_scores(): #gives top 5 places from the leaderboard
    file = open("leaderboard.txt", "r")
    lines = file.readlines()
    file.close()
    scores = []
    for line in lines:
        scores.append(int(line))
    return scores

def update_leaderboard(score): #updates the leaderboard
    file = open("leaderboard.txt", "r")
    lines = file.readlines()
    file.close()

    #clarifying lines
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
