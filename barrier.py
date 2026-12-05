	import pygame
	pygame.init() 
	screen=pygame.display.set_mode ([800,600]) #This will the dimensions of the layout of the game
	#Creating An If Statement to determine screen color
	running =True
	while running:
	    for event in pygame.event.get():
	        if event.type == pygame.QUIT:
	            running = False
	    screen.fill ([0,0,0]) #This should create a black background
	    pygame.draw.rect(screen,(0,255,0), (250,450,60,30))
	    pygame.display.flip() #updates your screen depending on the window screen
	pygame.quit()
	#Defining a Class/Objects for Barriers
	class Barriers:
	    def __init_(self,x,y):
	        self.x = x #This will store the sizes of the barriers horizontal
	        self.y= y #This will help us asign positions for the four barriers
	    def draw(self,screen):
	        pygame.draw.rect(screen,(0,255,0), (self.x,self.y,60,30)) # determines the height and length of the barrier 
			#Creating Objects for the four different Barriers
barrier1= Barriers(100,450)
barrier2= Barriers(260,450)
barrier3= Barriers(450,450)
barrier4= Barriers(640,450)

# Damanging the barriers
#barrier1.barrierdamage(0,3)
#print(barrier1.barriercollision(pygame.Rect(105,450,2,10)))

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
