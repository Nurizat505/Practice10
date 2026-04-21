import pygame, sys, random

pygame.init()

WIDTH, HEIGHT = 400, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake")

clock = pygame.time.Clock()

snake = [[100,100]]
direction = "RIGHT"
food = [200,200]

score = 0
level = 1
speed = 10

font = pygame.font.SysFont(None, 30)

def spawn_food():
    while True:
        pos = [random.randrange(0, WIDTH, 10), random.randrange(0, HEIGHT, 10)]
        if pos not in snake:
            return pos

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                direction = "UP"
            if event.key == pygame.K_DOWN:
                direction = "DOWN"
            if event.key == pygame.K_LEFT:
                direction = "LEFT"
            if event.key == pygame.K_RIGHT:
                direction = "RIGHT"

    head = snake[0][:]

    if direction == "UP": head[1] -= 10
    if direction == "DOWN": head[1] += 10
    if direction == "LEFT": head[0] -= 10
    if direction == "RIGHT": head[0] += 10


    if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
        break

    snake.insert(0, head)

    if head == food:
        score += 1
        food = spawn_food()
    else:
        snake.pop()

    
    if score % 3 == 0 and score != 0:
        level = score // 3 + 1
        speed = 10 + level * 2

    screen.fill((0,0,0))

    for block in snake:
        pygame.draw.rect(screen, (0,255,0), (*block,10,10))

    pygame.draw.rect(screen, (255,0,0), (*food,10,10))

    score_text = font.render(f"Score: {score}", True, (255,255,255))
    level_text = font.render(f"Level: {level}", True, (255,255,255))

    screen.blit(score_text, (10,10))
    screen.blit(level_text, (10,40))

    pygame.display.update()
    clock.tick(speed)