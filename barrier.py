	import pygame
	pygame.init() 
	screen=pygame.display.set_mode ([800,600]) #This will the dimensions of the layout of the game
#Defining a Class/Objects for Barriers
class Barriers:
    def __init__(self,x,y):
        self.x = x #This will store the positions of the barriers horizontal
        self.y= y #This will help us asign positions for the four barriers
        self.shape = [ #This will define the shape of the four barriers
            [0,0,0,1,1,1,1,0,0,0],
            [0,1,1,1,1,1,1,1,1,0],
            [1,1,1,1,1,1,1,1,1,1],
            [1,1,1,0,0,0,0,1,1,1],
            [1,1,1,0,0,0,0,1,1,1]
        ]
   
def draw(self,screen): # This will display the shape of the four barriers	
	pygame.draw.rect(screen,(0,255,0),(self.x, self.y,60,30)) #Created a rectangle determining the width,height and position that the barriers are going to be in
	#Creating Objects for the four different Barriers
barrier1= Barriers(75,450)
barrier2= Barriers(255,450)
barrier3= Barriers(435,450)
barrier4= Barriers(615,450)
	
#Damanging the barriers
barrier1.barrierdamage(0,3)
print(barrier1.barriercollision(pygame.Rect(105,450,2,10)))

def barrierdamage(self,row,column): #This will allow the barriers to break down if they are hit
        self.shape[row][column] =0
    def barriercollision(self,bullet):
        for row in range(5):
            for column in range(10):
                if self.shape[row][column] ==1:
                     block = pygame.Rect(self.x + column * 10, self.y + row * 10,10,10)
                     if block.colliderect(bullet):
                        self.barrierdamage(row,column)
                        return True
        return False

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
