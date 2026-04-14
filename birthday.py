import pygame

pygame.init()

WIDTH=500
HEIGHT=500

display_surface=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Birthday greetings")

running=True

star_bg=pygame.image.load("C:\\Users\\muham\\OneDrive\\Pictures\\Desktop\\Jet learn WANIYA\\Python Game Developer\\images\\sun.png")
star_bg=pygame.transform.scale(star_bg,(WIDTH,HEIGHT))



while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
         running=False

    display_surface.blit(star_bg,(0,0))

    pygame.display.update()