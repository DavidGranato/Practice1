import pygame
import random


pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("My Game")

clock = pygame.time.Clock()
background_color = (38, 38, 38)  # Hex: #262626

running = True

time = 400
width, height = screen.get_size()
movement_x, movement_y = width/2, height/2










def draw_circle(screen, color, x, y, radius, thickness):
    scale = 4
    size = radius * 2 + 2

    surface = pygame.Surface(
        (size * scale, size * scale), pygame.SRCALPHA
    )

    pygame.draw.circle(
        surface,
        color,
        (size * scale // 2, size * scale // 2),
        radius * scale,
        thickness * scale
    )

    surface = pygame.transform.smoothscale(surface, (size, size))

    screen.blit(surface, (x - size // 2, y - size // 2))


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                mouse_x, mouse_y = event.pos
                if mouse_x > (movement_x - time) and mouse_x < (movement_x + time):
                    if mouse_y > (movement_y - time) and mouse_y < (movement_y + time):
                        print("nice")
    screen.fill(background_color)


    if time > 0:
        time = int(time - 0.1)


    #print(time)
    draw_circle(screen, "white", movement_x, movement_y, time, 5)
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()