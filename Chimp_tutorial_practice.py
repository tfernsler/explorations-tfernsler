#Chimp tutorial from https://www.pygame.org/docs/tut/ChimpLineByLine.html

import os
import pygame as pg # as pg to shorten the reference from .pygame to .pg

# Paths that will be used later
# main_dir = os.path.split(os.path.abspath(__file__))[0]
# data_dir = os.path.join(main_dir, "data")

# function to load an image, which intakes a name, and optionally, a colorkey, which
#is used to represent a color of an image that is transparent
def lod_img(name, colorkey = None, scal = 1):
    #fulnm = os.path.join(data_dir, name) #creates a full file pathname 
    img = pg.image.load(name) #loads the image so that it is ready to be manipulated
    
    siz = img.get_size() #gets image size
    siz = (siz[0] * scal, siz[1] * scal) #set the scale size to the desired scale - scal var
    img = pg.transform.scale(img, siz) #scales the image
    
    img = img.convert() #"makes a copy of a surface and converts its color format to match the display"
    #idk how important this stuff is for the functionality of the game, but it deals with colorkey input
    if colorkey is not None: 
        if colorkey == -1:
            colorkey = img.get_at((0, 0))
        img.set_colorkey(colorkey, pg.RLEACCEL)
    return img, img.get_rect()
  
'''getting rid of all the sound stuff bc I'm not doing that in my game,
pretty much only fixing the things that are relevant to my game'''
# def lod_snd(nam):
#     class NoneSound: #idk how classes work, but I think this tutorial goes over that later
#         def play(self):
#             pass
#         
#     if not pg.mixer or not pg.mixer.get_init():
#         return NoneSound()
#     
#     fulnm = os.path.join(data_dir, nam)
#     snd = pg.mixer.Sound(fulnm)
#     
#     return snd

#classes, one for each object in the game: fist and chimp
#each class contains multiple functions, like a bundle of functions
# that describe an objects behavior
class Fist(pg.sprite.Sprite):
    '''moves clenched fist, following mouse'''
    
    def __init__(self):
        pg.sprite.Sprite.__init__(self) #calls the sprite initializer
        self.img, self.rect = lod_img("player.png", -1) #calling the lod_img func
        self.fist_offset = (-235, -80)
        self.punchng = False #self refers to the object that the class is describing
        
    def update(self):
        '''upate player position based on mouse position'''
        pos = pg.mouse.get_pos()
        self.rect.topleft = pos
        self.rect.move_ip(self.fist_offset) #saying self.fist_offset allows the fun to access the var in the other func
        if self.punchng:
            self.rect.move_ip(15, 25)
            
    #this intrigues me, I think it is how collision can work in my game - ish        
    def punch(self, target):
        '''returns true if fist collides with target - yes pls, how?'''
        if not self.punchng:
            self.punching = True
            hitbx = self.rect.inflate(-5, -5)
            return hitbx.colliderect(target.rect)
    
    def unpunch(self):
        '''calls var from first block, so the punching action ends'''
        self.punchng = False
        

class Chimp(pg.sprite.Sprite):
    '''moves monkey, and spins it when punched'''
    
    def __init__(self):
        pg.sprite.Sprite.__init__(self) #calling sprite initializer
        self.img, self.rect = lod_img("goal.png", -1, 4) #loads chimp image
        screen = pg.display.get_surface() #looking at the screen
        self.area = screen.get_rect()
        self.rect.topleft = 10, 90 #
        self.move = 18 #movement speed?
        self.dizzy = False #currently spinning? from punch
        
    
    def update(self):
        '''two states possible: walk or spin'''
        if self.dizzy:
            self._spin()
        else:
            self._walk()
        
    def _walk(self):
        '''move the monkey'''
        nwpos = self.rect.move((self.move, 0))
        if not self.area.contains(nwpos):
            #flips the image when it gets to the end - not the same as the flip function
            if self.rect.left < self.area.left or self.rect.right > self.area.right:
                self.move = -self.move
                nwpos = self.rect.move((self.move, 0))
                self.img = pg.transform.flip(self.img, True, False)
        self.rect = nwpos
        
    def _spin(self):
        '''spins monkey image'''
        cntr = self.rect.center #which point will the image spin around?
        self.dizzy = self.dizzy + 12
        if self.dizzy >= 360:
            self.dizzy = False
            self.img = self.og
        else:
            rotate = pg.transform.rotate
            self.img = self.img.get_rect(center=cntr)
            
    def punched(self):
        '''causes start of monkey spin'''
        if not self.dizzy:
            self.dizzy = True
            self.og = self.img
            
def main():
    pg.init()
    screen = pg.display.set_mode((1280, 480), pg.SCALED)
    pg.display.set_caption("monkE") #optional, just title of window
    pg.mouse.set_visible(False) #also optional, makes it look like the mouse is the fist
    
    bcgrnd = pg.Surface(screen.get_size())
    bcgrnd = bcgrnd.convert()
    bcgrnd.fill("lightblue") #set background color - if not work, maybe color i chose
    
    if pg.font:
        fnt = pg.font.Font(None, 64)
        txt = fnt.render("Pummel the chimp blah blah", True, (10, 10, 10))
        txtps = txt.get_rect(centerx=bcgrnd.get_width() / 2, y = 10)
        bcgrnd.blit(txt, txtps)
    #display the background    
    screen.blit(bcgrnd, (0, 0)) #draws the background
    pg.display.flip() #updates the screen
    
    #whiff_sound = lod_snd("whiff.wav")
    #punch_sound = lod_snd("punch.wav")
    
    chimp = Chimp()
    fist = Fist()
    #look into allsprites, whats going on there?
    allsprites = pg.sprite.Group((chimp, fist))
    clock = pg.time.Clock()
    
    going = True
    while going:
        clock.tick(60)
    
        for event in pg.event.get():
            if event.type == pg.QUIT:
                going = False
            elif event.type == pg.KEYDOWN and event.key == pg.K_ESCAPE:
                going = False
            elif event.type == pg.MOUSEBUTTONDOWN:
                if fist.punch(chimp):
                    #punch_sound.play()
                    chimp.punched()
                else:
                    pass
                    #whiff_sound.play()
            elif event.type == pg.MOUSEBUTTONUP:
                fist.unpunch()
    
        #also look into this
        allsprites.update
    
        screen.blit(bcgrnd, (0, 0)) #I feel like we already did this, but maybe not exactly?
        allsprites.draw(screen)
        pg.display.flip() #another update I guess?
    
    pg.quit()
    os.quit()
if __name__ == "__main__":
    main()
            
        
     
    
        
        
        