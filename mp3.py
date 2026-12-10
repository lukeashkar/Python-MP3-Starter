import pygame 
pygame.mixer.pre_init()
pygame.mixer.init()
pygame.init()

screen=pygame.display.set_mode(size=(600,500))
pygame.image.load("sunset.png")
  
while True:
    pygame.display
    pygame.mixer.set_volume(1.0)
    pygame.mixer.music.load("christmas.mp3")
    pygame.mixer.music.play(start=0.0)