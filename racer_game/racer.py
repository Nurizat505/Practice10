import pygame, sys, random, time

pygame.init()

FPS = 60
clock = pygame.time.Clock()

WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
YELLOW = (255, 215, 0)
GRAY = (60, 60, 60)

WIDTH = 400
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Game")

SPEED = 5
score = 0
road_y = 0

font = pygame.font.SysFont(None, 36)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("player.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 90))
        self.rect = self.image.get_rect(center=(WIDTH // 2, 520))

    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.left > 80:
            self.rect.move_ip(-5, 0)
        if keys[pygame.K_RIGHT] and self.rect.right < 320:
            self.rect.move_ip(5, 0)

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("enemy.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (50, 90))
        self.rect = self.image.get_rect(center=(random.randint(100, 300), 0))

    def move(self):
        self.rect.move_ip(0, SPEED)
        if self.rect.top > HEIGHT:
            self.rect.center = (random.randint(100, 300), 0)

class Coin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("coin.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (25, 25))
        self.rect = self.image.get_rect(center=(random.randint(100, 300), 0))

    def move(self):
        self.rect.move_ip(0, SPEED)
        if self.rect.top > HEIGHT:
            self.kill()

player = Player()
enemy = Enemy()

all_sprites = pygame.sprite.Group(player, enemy)
enemies = pygame.sprite.Group(enemy)
coins = pygame.sprite.Group()

INC_SPEED = pygame.USEREVENT + 1
pygame.time.set_timer(INC_SPEED, 2000)

while True:

    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == INC_SPEED:
            SPEED += 0.5

        if random.randint(1, 50) == 1:
            coin = Coin()
            coins.add(coin)
            all_sprites.add(coin)

    road_y += SPEED
    if road_y >= 40:
        road_y = 0

    screen.fill(GRAY)

    pygame.draw.line(screen, YELLOW, (80, 0), (80, HEIGHT), 5)
    pygame.draw.line(screen, YELLOW, (320, 0), (320, HEIGHT), 5)

    for y in range(-40, HEIGHT, 40):
        pygame.draw.rect(screen, WHITE, (195, y + road_y, 10, 20))

    for entity in all_sprites:
        entity.move()
        screen.blit(entity.image, entity.rect)

    player.move()

    for coin in coins:
        if player.rect.colliderect(coin.rect):
            coin.kill()
            score += 1

    if pygame.sprite.spritecollideany(player, enemies):
        screen.fill(RED)
        pygame.display.update()
        time.sleep(2)
        pygame.quit()
        sys.exit()

    text = font.render(f"Coins: {score}", True, BLACK)
    screen.blit(text, (250, 10))

    pygame.display.update()