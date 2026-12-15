""" Going back to pygame after a foray into the graphics module """
# references:
#     https://www.youtube.com/watch?v=8OMghdHP-zs - this is the
#       one that gave bad info and was not helpful
#     https://www.pygame.org/docs/tut/PygameIntro.html
#     https://www.pygame.org/docs/tut/ChimpLineByLine.html - tutorial on
#		punching a chimp, 
"""
goals: blit working, move an object with the wasd keys smoothly, gravity,
collision, win screen
goal 1, blit work: success
1.1 try looking at the guide I found on pygame website
goal 2, move an object with the arrow keys smoothly: success
2.1 used the circle moving thing on pygame.org as reference
goal 3, gravity: success, made it so when a key is not pressed,
the player moves down, need to change the condition for when
gravity is turned on so that it is when the player is not on the
ground, but overall, not bad
goal 4, collions
"""

import sys, pygame, level_map
pygame.init()

size = width, height = 1280, 720 #screen size

screen = pygame.display.set_mode(size) #makes the screen

#objects can be put in a dif file, probably will do that later
#Ground
objgr = pygame.image.load("grnd.png").convert() #loading an image,
#                                                added convert so
#                                                it blits better
objsp = pygame.image.load("spike.png").convert()
objyay = pygame.image.load("goal.png")
#Player
objpl = pygame.image.load("player.png")

#vars
running = True #making the game loop a var here gives more freedom to change later on
clock = pygame.time.Clock() #for framerate
#player position variable, vector2 means that it is a 2 dimensional vector, to
# which mathmatical operations can be done, for example, moving the player by changing
# the x or y values of the vector
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 3)

#level setup, the level map is a different file, if I get to the point of
# multiple levels, then this setup will need to change a little
def level1(screen):
    #lv01 is a list of positions for bits of ground
    #   the width can fit 25 grounds, and the height 14, hence the
    #   division
    lv01 = level_map.lv01
    x = 0
    lv01_grnd_pos = []
    lv01_death_pos = []
    #lv01 is a list of lists, so each item is the list of what should be
    # printed for the corresponding horizontal row
    for item in lv01:
        # I said range(len(item)) rather than range(25), which is the length
        # of the list, in case I decide to change it later.
        for val in range(len(item)):
            if item[val] == "x":
                screen.blit(objgr, ((width*(val)/25), height*(x/14)))
                re = (width*(val)/25, height*(x/14), (width*(val)/25)+50, height*(x/14)+50)
                lv01_grnd_pos.append((re))
                #lv01_grnd_pos.append((width*(val)/25, height*(x/14)))
            elif item[val] == "s":
                screen.blit(objsp, (width*(val)/25, height*(x/14)+25))
                lv01_death_pos.append((width*(val)/25, (height*(x/14))+25))
            elif item[val] == "g":
                screen.blit(objyay, (width*(val)/25, height*(x/14)))
                yay = (val)/25, height*(x/14)
            elif item[val] == " ":
                pass
        x += 1
    return lv01_grnd_pos

def move(dt, lst):
    gravity = True
    for val in lst:
        val_rect = pygame.Rect(val)
        if val_rect.collidepoint(player_pos):
            print("tru")
            #gravity = False
        
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    #this is the gravity variable, I need to replace the condition
    # so that gravity is on when the player is not on the ground,
    # but I have yet to figure out collision.
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

def main():
    dt = 0 # dt = delta time, a var that will be used for framerate
    listy = level1(screen)
    print(listy)
    while running: #game loop
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT:
                sys.exit() #makes it so python doesn't crash when the game window is closed
        
        screen.fill("black") #makes the screen black
        #blit = block image transfer
        screen.blit(objpl, player_pos) #blits the player image onto the screen
        # sets up the level
        level1(screen)
        # lets the player move using wasd
        move(dt, listy)     
        
        pygame.display.flip() #updates the whole screen, I think the first tutorial I watched was wrong.
        
        # makes it so fps won't exceed 60
        dt = clock.tick(60) / 1000 
if __name__ == "__main__":
    main()