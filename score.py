



from main import alien

#creating the scoring system
score = 0

def get_points(alien_type):
    if alien_type == 1:         #octopus = 10
        return 10
    elif alien_type == 2:       #crab = 20
        return 20
    elif alien_type == 3:       #squid = 40
        return 40

#when the player shoots down an alien this will add the ppropreite amount to the score
score = score + get_points(alien.alien_type)

print(score)

