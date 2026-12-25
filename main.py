import pygame, random
pygame.init()
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
w, h = screen.get_size()
w = w // 20 * 20
h = h // 20 * 20
clock = pygame.time.Clock()
x, y = w // 2, h // 2
dx, dy = 20, 0
food = (random.randrange(0, w, 20), random.randrange(0, h, 20))
yellow = (random.randrange(0, w, 20), random.randrange(0, h, 20))
snake = [(x, y)]
grow = 0

while True:
    for e in pygame.event.get():
        if e.type == pygame.MOUSEBUTTONDOWN:
            tx, ty = e.pos
            if abs(tx - x) > abs(ty - y):
                dx, dy = (20, 0) if tx > x else (-20, 0)
            else:
                dx, dy = (0, 20) if ty > y else (0, -20)
    x += dx
    y += dy
    x %= w
    y %= h
    snake.append((x, y))
    if (x, y) == food:
        grow += 1
        food = (random.randrange(0, w, 20), random.randrange(0, h, 20))
    if (x, y) == yellow:
        grow += 5
        yellow = (random.randrange(0, w, 20), random.randrange(0, h, 20))
    if grow > 0:
        grow -= 1
    else:
        snake.pop(0)
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 0, 0), (*food, 20, 20))
    pygame.draw.circle(screen, (255, 255, 0), (yellow[0] + 10, yellow[1] + 10), 18)
    for s in snake:
        pygame.draw.rect(screen, (0, 255, 0), (*s, 20, 20))
    pygame.display.update()
    clock.tick(8)
