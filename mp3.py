import pygame 
pygame.mixer.pre_init()
pygame.mixer.init()
pygame.init
pygame.display.init





while True:
    pygame.mixer.music.load('christmas.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    break   

from PIL import Image
with Image.open("winter.png") as img:
    img.show()    
   
    
 
    
    