import pygame 
pygame.mixer.pre_init()
pygame.mixer.init()
pygame.init





while True:
    pygame.mixer.music.load("christmas.mp3")
    pygame.mixer.music.play("christmas.mp3")
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
        break
    break   

from PIL import Image
with Image.open("winter.png") as im:
    im.rotate(0).show()    
   
    
 
    
    