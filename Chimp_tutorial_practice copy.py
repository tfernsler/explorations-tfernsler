#Chimp tutorial from https://www.pygame.org/docs/tut/ChimpLineByLine.html

import os
import pygame

# Paths that will be used later
# main_dir = os.path.split(os.path.abspath(__file__))[0]
# data_dir = os.path.join(main_dir, "data")

# function to load an image, which intakes a name, and optionally, a colorkey, which
#is used to represent a color of an image that is transparent
def lod_img(name, colorkey = None, scal = 1):
    #fulnm = os.path.join(data_dir, name) #creates a full file pathname 
    img = pygame.image.load(name) #loads the image so that it is ready to be manipulated
    img = img.convert() #"makes a copy of a surface and converts its color format to match the display"
    
    img = pygame.transform.scale_by(img, scal) #scales the image
    
    #idk how important this stuff is for the functionality of the game, but it deals with colorkey input
    if colorkey is not None: 
        if colorkey == -1:
            colorkey = img.get_at((0, 0))
        img.set_colorkey(colorkey, pygame.RLEACCEL)
    return img, img.get_rect()
  
'''getting rid of all the sound stuff bc I'm not doing that in my game,
pretty much only fixing the things that are relevant to my game'''
# def lod_snd(nam):
#     class NoneSound: #idk how classes work, but I think this tutorial goes over that later
#         def play(self):
#             pass
#         
#     if not pygame.mixer or not pygame.mixer.get_init():
#         return NoneSound()
#     
#     fulnm = os.path.join(data_dir, nam)
#     snd = pygame.mixer.Sound(fulnm)
#     
#     return snd

#classes, one for each object in the game: fist and chimp
#each class contains multiple functions, like a bundle of functions
# that describe an objects behavior
class Fist(pygame.sprite.Sprite):
    '''moves clenched fist, following mouse'''
    
    def __init__(self):
        pygame.sprite.Sprite.__init__(self) #calls the sprite initializer
        self.img, self.rect = lod_img("player.png", -1) #calling the lod_img func
        self.fist_offset = (-235, -80)
        self.punchng = False #self refers to the object that the class is describing
        
    def update(self):
        '''upate player position based on mouse position'''
        pos = pygame.mouse.get_pos()
        self.rect.topleft = pos
        self.rect.move_ip(self.fist_offset) #saying self.fist_offset allows the fun to access the var in the other func
        if self.punchng:
            self.rect.move_ip(15, 25)
            
    #this intrigues me, I think it is how collision can work in my game - ish        
    def punch(self, target):
        '''returns true if fist collides with target - yes pls, how?'''
        if not self.punchng:
            self.punchng = True
            hitbx = self.rect.inflate(-5, -5)
            return hitbx.colliderect(target.rect)
    
    def unpunch(self):
        '''calls var from first block, so the punchng action ends'''
        self.punchng = False
        

class Chimp(pygame.sprite.Sprite):
    '''moves monkey, and spins it when punched'''
    
    def __init__(self):
        pygame.sprite.Sprite.__init__(self) #calling sprite initializer
        self.img, self.rect = lod_img("goal.png", -1, 4) #loads image
        screen = pygame.display.get_surface() #looking at the screen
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
                self.img = pygame.transform.flip(self.img, True, False)
        self.rect = nwpos
        
    def _spin(self):
        '''spins monkey image'''
        cntr = self.rect.center #which point will the image spin around?
        self.dizzy = self.dizzy + 12
        if self.dizzy >= 360:
            self.dizzy = False
            self.img = self.og
        else:
            rotate = pygame.transform.rotate
            self.img =rotate(self.og, self.dizzy)
        self.rect = self.img.get_rect(center=cntr)
            
    def punched(self):
        '''causes start of monkey spin'''
        if not self.dizzy:
            self.dizzy = True
            self.og = self.img
            
def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 480), pygame.SCALED)
    pygame.display.set_caption("monkE") #optional, just title of window
    pygame.mouse.set_visible(False) #also optional, makes it look like the mouse is the fist
    
    #setting up the background
    bcgrnd = pygame.Surface(screen.get_size())
    bcgrnd = bcgrnd.convert()
    bcgrnd.fill("lightblue") #set background color - if not work, maybe color i chose
    
    if pygame.font:
        fnt = pygame.font.Font(None, 64)
        txt = fnt.render("Pummel the chimp blah blah", True, (10, 10, 10))
        txtps = txt.get_rect(centerx=bcgrnd.get_width() / 2, y = 10)
        bcgrnd.blit(txt, txtps)
    
    #display the background    
    screen.blit(bcgrnd, (0, 0)) #draws the background
    pygame.display.flip() #updates the screen
    
    #whiff_sound = lod_snd("whiff.wav")
    #punch_sound = lod_snd("punch.wav")
    chimp = Chimp()
    fist = Fist()
    #look into allsprites, whats going on there?
    all_sprites = pygame.sprite.Group((chimp, fist))
    clock = pygame.Clock()
    
    going = True
    while going:
        clock.tick(60)
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                going = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                going = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if fist.punch(chimp):
                    #punch_sound.play()
                    chimp.punched() #hit
                else:
                    pass #miss
                    #whiff_sound.play()
            elif event.type == pygame.MOUSEBUTTONUP:
                fist.unpunch()
    
        #also look into this
        all_sprites.update()
    
        screen.blit(bcgrnd, (0, 0)) #I feel like we already did this, but maybe not exactly?
        all_sprites.draw(screen) #why?????????? Just WORKKKKKKKKKKKKKK
        pygame.display.flip() #another update I guess?
    
    pygame.quit()
    os.quit()
if __name__ == "__main__":
    main()
            
        
     
    
        
        
        