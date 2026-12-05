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
	
