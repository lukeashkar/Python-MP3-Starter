import pygame 
pygame.mixer.init()
pygame.init
import tkinter as tk


















which_song= int(input("which sone do you want to play?(1,2, or 3)"))













if which_song==1:

    from PIL import Image
    im =  Image.open("winter.png")
    im.show()    




    while True:
        pygame.mixer.music.load('christmas.mp3')
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        break   

if which_song==2:

    from PIL import Image
    im =  Image.open("sunset.png")
    im.show()    
    
    
    
    
    while True:
            pygame.mixer.music.load('Homecoming.mp3')
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            break
 
    
if which_song==3:
        from PIL import Image
        im =  Image.open("primal kyogre.png")
        im.show()    
           
           
           
           
        while True:
                   pygame.mixer.music.load('water.mp3')
                   pygame.mixer.music.play()
                   while pygame.mixer.music.get_busy():
                       pygame.time.Clock().tick(10)
                   break