#import neccasary libraries
import pygame
#inititalize required modules
pygame.init()
#set up window required
screen = pygame.display.set_mode((400,500))
#create new loop until user quits the game
done = False

while not done:
    #clear the event queue
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    #make the changes visible
    pygame.display.flip()
            