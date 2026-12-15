# - lock picking/puzzle game, need to type in the correct combination of numbers in order to win
""" Going back to pygame after a foray into the graphics module """
# references:
#     https://www.youtube.com/watch?v=8OMghdHP-zs - this is the
#       one that gave bad info and was not helpful
#     https://www.pygame.org/docs/tut/PygameIntro.html
#     https://www.pygame.org/docs/tut/ChimpLineByLine.html - tutorial on
#		punching a chimp, 
"""
goals: blit working, move an object with the wasd keys smoothly,some kind of meaningful
player interaction, win screen
goal 1, blit work: success
1.1 try looking at the guide I found on pygame website
goal 2, move an object with the WASD keys smoothly: success
goal 3, meaningful player interaction: success, if the player
    types in the correct numbers, they win!
goal 4, win screen: success, mostly, I could make it pretty,
    but it works
"""

import sys, pygame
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
running = False #making the game loop a var here gives more freedom to change later on
clock = pygame.time.Clock() #for framerate
#player position variable, vector2 means that it is a 2 dimensional vector, to
# which mathmatical operations can be done, for example, moving the player by changing
# the x or y values of the vector
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 3)

#four positions player has to go to
tm = (width/2, height/6)
bm = (width/2, height*5/6)
rm = (width/8, height/2)
lm = (width*7/8, height/2)
#two lists that need to match in order to win
#secret code = 1234
lst_win = [1, 2, 3, 4]
lst_guess = []

#goal: put four objects on the screen, one in each direction - ish,
def lvl_setup(screen):
    screen.blit(objyay, tm)
    screen.blit(objyay, bm)
    screen.blit(objyay, rm)
    screen.blit(objyay, lm)

def lock():
    #get keys
    keys_ = pygame.key.get_just_pressed()
    if (height/6)+25 > player_pos.y > (height/6)-25 and (width/2)+25 > player_pos.x > (width/2)-25: #top middle
        #get secret number
        text = "Secret number A?"
        fnt = pygame.font.Font(None, 64)
        base_text_surf = fnt.render(text, True, "pink")
        screen.blit(base_text_surf, (height/2, width/2))
        #     # display user guess:
        inp = "Your Guess: "
        if keys_[pygame.K_1]:
            inp = "Your Guess: 1"
        elif keys_[pygame.K_2]:
            inp = "Your Guess: 2"
        elif keys_[pygame.K_3]:
            inp = "Your Guess: 3"
        elif keys_[pygame.K_4]:
            inp = "Your Guess: 4"
        fnt = pygame.font.Font(None, 64)
        base_surf = fnt.render(inp, True, "pink")
        screen.blit(base_surf, (width/2+20, height/10))
        #determins if the guess is correct
        if keys_[pygame.K_1]:
            lst_guess.append(1)
        elif keys_[pygame.K_4] or keys_[pygame.K_3] or keys_[pygame.K_2]:
            lst_guess.append(False)
            #return a_tm
        #print("tm")
        #display thing for input
    elif (height*5/6)+25 > player_pos.y > (height*5/6)-25 and (width/2)+25 > player_pos.x > (width/2)-25: #bottom middle
        #get secret number
        text = "Secret number B?"
        fnt = pygame.font.Font(None, 64)
        base_text_surf = fnt.render(text, True, "pink")
        screen.blit(base_text_surf, (height/2, width/2))
        # display user guess:
        inp = "Your Guess: "
        if keys_[pygame.K_1]:
            inp = "Your Guess: 1"
        elif keys_[pygame.K_2]:
            inp = "Your Guess: 2"
        elif keys_[pygame.K_3]:
            inp = "Your Guess: 3"
        elif keys_[pygame.K_4]:
            inp = "Your Guess: 4"
        fnt = pygame.font.Font(None, 64)
        base_surf = fnt.render(inp, True, "pink")
        screen.blit(base_surf, (width/2+20, height/10))
        if keys_[pygame.K_2]:
            lst_guess.append(2)
        elif keys_[pygame.K_4] or keys_[pygame.K_3] or keys_[pygame.K_1]:
            lst_guess.append(False)
            #return b_bm
        #print("bm")
        #thing for input
    elif (height/2)+25 > player_pos.y > (height/2)-25 and (width*7/8)+25 > player_pos.x > (width*7/8)-25: #right middle
        #get secret number
        text = "Secret number C?"
        fnt = pygame.font.Font(None, 64)
        base_text_surf = fnt.render(text, True, "pink")
        screen.blit(base_text_surf, (height/2, width/2))
        # display user guess:
        inp = "Your Guess: "
        if keys_[pygame.K_1]:
            inp = "Your Guess: 1"
        elif keys_[pygame.K_2]:
            inp = "Your Guess: 2"
        elif keys_[pygame.K_3]:
            inp = "Your Guess: 3"
        elif keys_[pygame.K_4]:
            inp = "Your Guess: 4"
        fnt = pygame.font.Font(None, 64)
        base_surf = fnt.render(inp, True, "pink")
        screen.blit(base_surf, (width/2+20, height/10))
        if keys_[pygame.K_3]:
            lst_guess.append(3)
        elif keys_[pygame.K_4] or keys_[pygame.K_2] or keys_[pygame.K_1]:
            lst_guess.append(False)
            #return c_rm
        #print("rm")
        #thing for input
    elif (height/2)+25 > player_pos.y > (height/2)-25 and (width/8)+25 > player_pos.x > (width/8)-25: #left middle
        #get secret number
        text = "Secret number D?"
        fnt = pygame.font.Font(None, 64)
        base_text_surf = fnt.render(text, True, "pink")
        screen.blit(base_text_surf, (height/2, width/2))
        # display user guess:
        inp = "Your Guess: "
        if keys_[pygame.K_1]:
            inp = "Your Guess: 1"
        elif keys_[pygame.K_2]:
            inp = "Your Guess: 2"
        elif keys_[pygame.K_3]:
            inp = "Your Guess: 3"
        elif keys_[pygame.K_4]:
            inp = "Your Guess: 4"
        fnt = pygame.font.Font(None, 64)
        base_surf = fnt.render(inp, True, "pink")
        screen.blit(base_surf, (width/2+20, height/10))
        if keys_[pygame.K_4]:
            lst_guess.append(4)
            #return d_lm
            print(lst_win)
        elif keys_[pygame.K_3] or keys_[pygame.K_2] or keys_[pygame.K_1]:
            lst_win.append(False)
    else:
        pass
    
def move(dt):     
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt

def main():
    dt = 0 # dt = delta time, a var that will be used for framerate
    
    #pre game setup:
    print("Welcome, this is a puzzle game, each of the four snowflakes is associated with")
    print("a number: either 1, 2, 3, or 4, and it is your job to guess the correct order")
    print("use the WASD keys to move, and enter a number when prompted")
    
    while True:
        ready = input("Are you ready? (y/n): ")
        if ready == "y":
            running = True
            break
        else:
            print("ok, go away then")
    
    while running: #game loop
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT:
                sys.exit() #makes it so python doesn't crash when the game window is closed
        
        screen.fill("black") #makes the screen black
        #blit = block image transfer
        lvl_setup(screen)
        screen.blit(objpl, player_pos) #blits the player image onto the screen
        win_q = 0
        for val in lst_guess:
            if not val == False:
                win_q += 1
        if win_q == 4:
            text = "You Win!"
            fnt = pygame.font.Font(None, 64)
            base_text_surf = fnt.render(text, True, "pink")
            screen.blit(base_text_surf, ((width/2)-100, (height/2)))
            
        #checks if player is in correct position, then prompts for input
        lock()
            
        # lets the player move using wasd
        move(dt)     
        
        pygame.display.flip() #updates the whole screen, I think the first tutorial I watched was wrong.
        
        # makes it so fps won't exceed 60
        dt = clock.tick(60) / 1000
    
    
if __name__ == "__main__":
    main()