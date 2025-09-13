import pygame
import time

pygame.init()

WIDTH = 1000
HEIGHT = 800

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("Lightbulbs")


off = pygame.image.load("images/lightbulb.png")
on = pygame.image.load("images/lightbulb_on.png")
pink = pygame.image.load("images/lightbulb_pink.png")
blue = pygame.image.load("images/lightbulb_blue.png")
disco_off = pygame.image.load("images/discoball.png")
disco_on = pygame.image.load("images/discoball_on.png")

light_on = False
pink_on = False
blue_on = False
disco = False


while True:
    if light_on == True:
        screen.fill((0,0,0))
        if pink_on:
            screen.blit(pink, (WIDTH/2, HEIGHT/2))
            pygame.display.update()
        elif blue_on:
            screen.blit(blue, (WIDTH/2, HEIGHT/2))
            pygame.display.update()
        elif disco:
            screen.blit(disco_on, (WIDTH/2, HEIGHT/2))
            pygame.display.update()
    else:
        screen.fill((255, 255, 255))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
        if event.type == pygame.MOUSEBUTTONUP:
            light_on = False
            screen.blit(on, (WIDTH/2, HEIGHT/2))
            pygame.display.update()
        if event.type == pygame.MOUSEBUTTONDOWN:
            light_on = True
            screen.blit(off, (WIDTH/2, HEIGHT/2))
            pygame.display.update()
        if event.type == pygame.KEYDOWN:
            light_on = True
            if event.type == pygame.K_p:
                pink_on = True
                blue_on = False
                disco = False
            elif event.type == pygame.K_b:
                blue_on = True
                pink_on = False
                disco = False
            elif event.type == pygame.K_SPACE:
                disco = True
                blue_on = False
                pink_on = False
        
    

