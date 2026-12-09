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
objsp = pygame.image.load("spike.png").convert()
objgrRect = objgr.get_rect() #getting the loaded imagse rect
#Player
objpl = pygame.image.load("player.png")
objplRect = objpl.get_rect()

#vars

running = True #making the game loop a var here gives more freedom to change later on
clock = pygame.time.Clock() #for framerate
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

#level setup, that can also be a dif file
#also, blits is a method, but I can't figure it out right now,
# so I'm doing it the clunky way

def level1(screen):
    #list of positions for bits of ground
    #   the width can fit 25 grounds, and the height 14, hence the
    #   division
#     x = 0
#     ls05 = ["x", "x", "x", "n", "", "n", "", "", "", "", "x", "x", "x", "n", "", "", "", "", "", "x", "x", "x", "x", "x", "x"]
#     dict_pos = {}
#     for val in range(len(ls05)):
#         if ls05[val] == "x":
#             screen.blit(objgr, ((width*(val)/25)-25*x, height*(x/14)))
#             dict_pos.update({(width*(val)/25)-25*x: height*(x/14)})
#         elif ls05[val] == "s":
#             screen.blit(objsp, (width*(val)/25, height*(x/14)))
#         elif ls05[val] == "":
#             pass
#         else:
#             x+=1
#     #print(dict_pos)
#     """return ground_pos"""
#     return dict_pos
    pass
            
#width*(1/(ls05.index(item)+1))
def move(dt):
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if not keys[pygame.K_s]:
        player_pos.y += 300 * dt
#     for value, key in dict_pos.items():
#         #need a for loop to compare player_pos and vals in dict_pos
#         if player_pos.y >= value-5 and player_pos.y <= value-1 and player_pos.x >= key-5 and player_pos.x >= key-1:
#             player_pos.y += 300 * dt
#             print("yesss")
#         else:
#             pass
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

def main():
    dt = 0 # dt = delta time, a var that will be used for framerate
    while running: #game loop
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT:
                sys.exit() #makes it so python doesn't crash when the game window is closed
        
        screen.fill("black") #makes the screen black
        #blit = block image transfer
        screen.blit(objpl, player_pos) #blits the image onto the screen
        #dict_pos = level1(screen)
        #print(dict_pos)
        level_map.main()
        move(dt)     
        
        pygame.display.flip() #updates the whole screen, I think the first tutorial I watched was wrong.
        
        # makes it so fps won't exceed 60
        dt = clock.tick(60) / 1000 
if __name__ == "__main__":
    main()