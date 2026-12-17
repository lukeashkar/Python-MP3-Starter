import pygame 
pygame.mixer.init()
pygame.init
import tkinter as tk











logo = tk.PhotoImage(file="winter.png")














def music_1():

    from PIL import Image
    im =  Image.open("winter.png")
    im.show()    




    while True:
        pygame.mixer.music.load('christmas.mp3')
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        break   

def music_2():
    from PIL import Image
    im =  Image.open("sunset.png")
    im.show()    
    
    
    
    
    while True:
            pygame.mixer.music.load('Homecoming.mp3')
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
            break

def music_3():
        from PIL import Image
        im =  Image.open("primal kyogre.png")
        im.show()    
           
           
           
           
        while True:
                   pygame.mixer.music.load('water.mp3')
                   pygame.mixer.music.play()
                   while pygame.mixer.music.get_busy():
                       pygame.time.Clock().tick(10)
                   break












while True:
    import tkinter as tk
    window = tk.Tk()
    window.geometry("300x200")
    button1 = tk.Button(window, text="chistmas", command= music_1)
    button1.pack(side="left")
    button2 = tk.Button(window, text="kanye", command= music_2)
    button2.pack(side="left")
    button3 = tk.Button(window, text="w intro", command= music_3)
    button3.pack(side="left")
    window.mainloop()
    break
