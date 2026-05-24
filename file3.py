import pygame
pygame.init()
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("STREET FIGHTER")
font = pygame.font.SysFont("Arial", 36)
smallfont = pygame.font.SysFont("Arial", 24)
running = True
while running == True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill((20, 20, 40))
    pygame.draw.rect(screen, (0, 150, 255), (50, 100, 150, 150))
    pygame.draw.rect(screen, (255, 80, 80), (400, 100, 150, 150))
    text1 = font.render("STREET FIGHTER", True, (255, 215, 0))
    text2 = smallfont.render("Player 1", True, (255, 255, 255))
    text3 = smallfont.render("Player 2", True, (255, 255, 255))
    text4 = smallfont.render("Press ENTER to start", True, (255, 255, 255))
    text5 = smallfont.render("Score: 0", True, (255, 255, 255))
    screen.blit(text1, (210, 20))
    screen.blit(text2, (85, 260))
    screen.blit(text3, (435, 260))
    screen.blit(text4, (190, 300))
    screen.blit(text5, (250, 350))
    pygame.display.flip()
pygame.quit()