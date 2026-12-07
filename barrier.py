import pygame
pygame.init() 

screen=pygame.display.set_mode ([800,600]) #This will the dimensions of the layout of the game

#Defining a Class/Objects for Barriers
class Barriers:
    def __init__(self,x,y):
        self.x = x #This will store the positions of the barriers horizontal
        self.y= y #This will help us asign positions for the four barriers
        self.shape = [ #This will define the shape of the four barriers
            [0,0,0,3,3,3,3,0,0,0], # Changed it to 4's instead of 1's because it is now storing the barrier health as well
            [0,3,3,3,3,3,3,3,3,0],
            [3,3,3,3,3,3,3,3,3,3],
            [4,4,4,0,0,0,0,3,3,3],
            [4,4,4,0,0,0,0,4,4,4]
        ]

    def draw(self,screen): # This will display the shape of the four barriers
        for row in range(5):
            for column in range(10):
              barrierhealth = self.shape[row][column]
              if barrierhealth > 0: # If the barrierhealth is greater than 0 it will show
                    #Determining the barrier health color
               if barrierhealth == 3:
                barriercolor = (0,255,0)
               elif barrierhealth== 2:
                    barriercolor= (0,190,0)
               else:
                    barriercolor =(0,0,0)
              
              #  if self.shape[row][column] ==1: # determines wheter the shape rows are on or not using the 1's and 0's
               pygame.draw.rect(screen, barriercolor,(self.x + column * 10, self.y + row * 10,10,10)) #defines the ,color,barrier position/ height & size of the barrier

    def barrierdamage(self,row,column): #This will allow the barriers to break down if they are hit
        self.shape[row][column] -=1
    def barriercollision(self,bullet):
        for row in range(5):
            for column in range(10):
                blockhealth = self.shape[row][column]
                if blockhealth > 0:
                     block = pygame.Rect(self.x + column * 10, self.y + row * 10,10,10)
                     if block.colliderect(bullet):
                        self.barrierdamage(row,column)
                        return True
        return False
#Creating Objects for the four different Barriers
barrier1= Barriers(75,450)
barrier2= Barriers(255,450)
barrier3= Barriers(435,450)
barrier4= Barriers(615,450)

# Damanging the barriers
#barrier1.barrierdamage(0,3)
#print(barrier1.barriercollision(pygame.Rect(105,400,2,10)))


#Creating An If Statement to determine screen color
running =True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill ([0,0,0]) #This should create a black background
#This should allow the four barriers to show 
    barrier1.draw(screen) 
    barrier2.draw(screen)
    barrier3.draw(screen)
    barrier4.draw(screen)

    pygame.display.flip() #updates your screen depending on the window screen

pygame.quit()
