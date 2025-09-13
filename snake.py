import pygame
import random
import threading
import time

clock = pygame.time.Clock()
score = 0

#20x20 display, cube sizes?
scr = pygame.display.set_mode((400, 400))

pygame.init()

cube = pygame.Rect((0, 0), (18, 18))
def draw_background():
    
    scr.fill((0, 15, 0))
    for i in range(20):
        for ii in range(20):
            cube.x = ii*20+1
            cube.y = i*20+1

            pygame.draw.rect(scr, (0, 5, 0), cube)

apple = pygame.Rect((0, 0), (18, 18))
def create_apple():
    apple.x = random.randint(0, 19)*20
    apple.y = random.randint(0, 19)*20

snake = [[10, 10], [10, 9], [10, 8], [10, 7], [10, 6], [10, 5]]

direction = "left"
def snake_controller():
    for i in range(len(snake) - 1, 0, -1):
        snake[i][0] = snake[i - 1][0]
        snake[i][1] = snake[i - 1][1]

    if direction == "left":
        snake[0][0] -= 1
    elif direction == "right":
        snake[0][0] += 1
    elif direction == "up":
        snake[0][1] -= 1
    elif direction == "down":
        snake[0][1] += 1


def draw_snake():
    global score
    for i in range(len(snake)):
        cube.x = snake[i][0]*20+1
        cube.y = snake[i][1]*20+1

        if cube.colliderect(apple):
            create_apple()
            score += 1
            if direction == "up":
                pass
            elif direction == "down":
                pass
            elif direction == "left":
                pass
            elif direction == "right":
                pass

        pygame.draw.rect(scr, (0, 200, 0), cube)

run = True

create_apple()

run = True
while run:
    
    draw_background()  
    draw_snake()
    pygame.draw.rect(scr, (200, 0, 0), apple)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        direction = "up"
    elif keys[pygame.K_DOWN]:
        direction = "down"
    elif keys[pygame.K_LEFT]:
        direction = "left"
    elif keys[pygame.K_RIGHT]:
        direction = "right"
    snake_controller()

    pygame.display.flip()

    time.sleep(0.1)
    clock.tick(5)

pygame.quit()
