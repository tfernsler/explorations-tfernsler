#attempting to make a platformer using only the graphics module, wish me luck
"""goal: make a window with a circle that moves when the arrow keys are pressed - success!
breakdown:
1. draw window
2. draw circle
3. move the circle with keys
    3.1 take input from the arrow keys
    3.2 translate that input to movement
        ex: when left arrow down, move left += 1
4. make sure it doesn't crash thonny when the window is closed
5. use animation to make the circle movement smoother
"""
"""goal 2: circle collides with other objects
"""
"""goal 3: when circle touches goal obj, game says "you win!"
1. collision
"""
import graphics, level_map

WW = 1280
WH = 720

#a and b are variables that can be changed through keyboard input
a = 10
b = 10

def draw_circle(win, a, b):
    # creates a red circle1 at a point pnt1, with a radius rad1
    pnt1 = graphics.Point(a, b)
    rad1 = 20
    circle1 = graphics.Circle(pnt1, rad1)
    color = "forestgreen"
    circle1.setFill(color)
    
    return circle1
    
def draw_rect():
    rec1 = graphics.Rectangle(graphics.Point(20,600), graphics.Point(1260,700))
    rec1.setFill("pink")
    
    return rec1
    
def move(win, obj):
    #for i in range(60):
    while True:
        key = win.checkKey() #gets the key that is being pressed
        # moves circle when the corresponding keys are pressed
        centerPoint = obj.getCenter() #gets the position of the circle
        if  key == "Down":
            obj.move(0, 5)
        elif key == "Up":
            obj.move(0, -5)
        elif key == "Right":
            obj.move(5, 0)
            #print(centerPoint)
        elif key == "Left":
            obj.move(-5, 0)     
        elif centerPoint.getX() >= 1260 and centerPoint.getY() >= 560: #need to put wincon here, will break loop when met
            break
        else:
            continue
        #update(30)
def posit(win):
    x = 0
    lv01 = level_map.lv01
    for item in lv01:
        # I said range(len(item)) rather than range(25), which is the length
        # of the list, in case I decide to change it later.
        for val in range(len(item)):
            if item[val] == "x":
                circletarget = draw_circle(win, WW*(x/25), WH*(x/14))
                circletarget.draw(win)
                #re = (width*(val)/25, height*(x/14), (width*(val)/25)+50, height*(x/14)+50)
                #lv01_grnd_pos.append((re))
                #lv01_grnd_pos.append((width*(val)/25, height*(x/14)))
#             elif item[val] == "s":
#                 #screen.blit(objsp, (width*(val)/25, height*(x/14)+25))
#                 lv01_death_pos.append((width*(val)/25, (height*(x/14))+25))
#             elif item[val] == "g":
#                 #screen.blit(objyay, (width*(val)/25, height*(x/14)))
#                 yay = (val)/25, height*(x/14)
#             elif item[val] == " ":
#                 pass
        x += 1
def winning():
    #win_image = Image((WW/2, WH/2), you_win_image.png)
    pass

def main():
#level setup, needs to be before game loop functions
    win = graphics.GraphWin("Jumpy jump",WW,WH, autoflush=False) #creates the window
    win.setBackground("lightgreen") # give it a nice bkgrnd color
    
    circle1 = draw_circle(win, a, b)

    win.update()
    # actually draws the circle
    circle1.draw(win)
    #drawing the ground
    rec1 = draw_rect()
    rec1.draw(win)
    posit(win)
    score = 0
#game loop functions
    while True:
        move(win, circle1)
        
    win_image = graphics.Image(graphics.Point(WW/2, WH/2), "you_win_image.png")
    win_image.draw(win)
    
    
if __name__ == "__main__":
    main()