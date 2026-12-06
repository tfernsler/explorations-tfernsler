""" Going back to pygame after a foray into the graphics module,
pls work"""
# references:
#     https://www.youtube.com/watch?v=8OMghdHP-zs - this is the
#       one that gave bad info and was not helpful
#     https://www.pygame.org/docs/tut/PygameIntro.html
"""goals: blit work, move an object with the arrow keys smoothly, gravity,
collision, win screen
goal 1, blit work: success
1.1 try looking at the guide I found on pygame website
goal 2, move an object with the arrow keys smoothly: success
2.1 used the circle moving thing on pygame.org as reference
goal 3, gravity: success, made it so when a key is not pressed,
the player moves down.
goal 4, collions
4.1
"""

import sys, pygame, level_map
pygame.init()

size = width, height = 1280, 720 #screen size

screen = pygame.display.set_mode(size) #makes the screen

#objects can be put in a dif file, probably will do that later
#Ground
objgr = pygame.image.load("grnd.png").convert() #loading an image
#                                                added convert so
#                                                it blits better
objgrRect = objgr.get_rect() #turning the loaded image into a rect
#Player
objpl = pygame.image.load("player.png")
objplRect = objpl.get_rect()

#vars
#dt = 0 # dt = delta time, a var that will be used for framerate
running = True #making the game loop a var here gives more freedom to change later on
clock = pygame.time.Clock() #for framerate
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

#level setup, that can also be a dif file
#also, blits is a method, but I can't figure it out right now,
# so I'm doing it the clunky way
test = pygame.draw.rect(screen, "black", objgrRect)
def level1(screen):
    #list of positions for bits of ground
    #   the width can fit 25 grounds, and the height 14, hence the
    #   division
    lst = [(width*1/25, height*1/14),(width*2/25, height*2/14), (width*3/25, height*3/14),
           (width*4/25, height*4/14)]
    for item in lst:
        screen.blit(objgr, item)

def move(dt):
    keys = pygame.key.get_pressed()
    grav = objplRect.colliderect(test)
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if grav == False:
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

def main():
    dt = 0
    while running: #game loop
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT:
                sys.exit() #makes it so python doesn't crash when the game window is closed
        
        screen.fill("black") #makes the screen black
        #blit = block image transfer
        screen.blit(objpl, player_pos) #blits the image onto the screen
        level1(screen)
        
        move(dt)     
        
        pygame.display.flip() #updates the whole screen, I think the first tutorial I watched was wrong.
        
        # makes it so fps won't exceed 60
        dt = clock.tick(60) / 1000 
if __name__ == "__main__":
    main()