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
import graphics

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
    
def draw_rect(win):
    #draws a rectangle between points a and b
    pnt_a = graphics.Point(25,25)
    pnt_b = graphics.Point(160,90)
    rec1 = graphics.Rectangle(pnt_a, pnt_b)
    rec1.setFill(graphics.color_rgb(64, 64, 255))
    rec1.draw(win)
    
def move(win, obj):
    while True:
        key = win.getKey() #gets the key that is being pressed
        # moves circle when the corresponding keys are pressed
        if key == "Up":
            obj.move(0, -5)
        elif key == "Down":
            obj.move(0, 5)
        elif key == "Right":
            obj.move(5, 0)
        elif key == "Left":
            obj.move(-5, 0)
            
        elif key == "q":
            break

def main():
    win = graphics.GraphWin("Jumpy jump",WW,WH)# RemEMBER AUTOFLUSH IS WEHAT I"M DOING RN #creates the window
    win.setBackground("lightgreen") # give it a nice bkgrnd color
    
    circle1 = draw_circle(win, a, b)
    # actually draws the circle
    circle1.draw(win)
    move(win, circle1)
    
    
if __name__ == "__main__":
    main()