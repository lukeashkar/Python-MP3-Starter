import pygame 
pygame.mixer.pre_init()
pygame.mixer.init()
pygame.init()

screen=pygame.display.set_mode(size=(600,500))
winter=pygame.image.load("winter.png")
winter=pygame.image.load("winter.png").convert()
screen.blit(winter, (600, 500))
pygame.display.flip()
while True:
    pygame.display
    pygame.mixer.music.load("christmas.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)