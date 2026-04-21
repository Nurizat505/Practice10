import pygame, sys

pygame.init()

WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint")

canvas = pygame.Surface((WIDTH, HEIGHT))
canvas.fill((255,255,255))

WHITE = (255,255,255)
BLACK = (0,0,0)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
GRAY = (200,200,200)

color = BLACK
tool = "draw"

drawing = False
start_pos = (0,0)

colors = [BLACK, RED, GREEN, BLUE]
color_rects = []

for i, c in enumerate(colors):
    rect = pygame.Rect(10 + i*50, 10, 40, 40)
    color_rects.append((rect, c))

tools = ["draw", "rect", "circle", "eraser"]
tool_rects = []

for i, t in enumerate(tools):
    rect = pygame.Rect(250 + i*80, 10, 70, 40)
    tool_rects.append((rect, t))

while True:
    screen.blit(canvas, (0,0))

    pygame.draw.rect(screen, GRAY, (0,0,WIDTH,60))

    for rect, c in color_rects:
        pygame.draw.rect(screen, c, rect)

    for rect, t in tool_rects:
        pygame.draw.rect(screen, WHITE, rect)
        font = pygame.font.SysFont(None, 24)
        text = font.render(t, True, BLACK)
        screen.blit(text, (rect.x+5, rect.y+10))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos

            for rect, c in color_rects:
                if rect.collidepoint(x,y):
                    color = c

            for rect, t in tool_rects:
                if rect.collidepoint(x,y):
                    tool = t

            if y > 60:
                drawing = True
                start_pos = event.pos

        if event.type == pygame.MOUSEBUTTONUP:
            if drawing:
                end_pos = event.pos
                x1,y1 = start_pos
                x2,y2 = end_pos

                rect = pygame.Rect(min(x1,x2), min(y1,y2), abs(x2-x1), abs(y2-y1))

                if tool == "rect":
                    pygame.draw.rect(canvas, color, rect, 2)

                if tool == "circle":
                    radius = int(((x2-x1)**2 + (y2-y1)**2)**0.5)
                    pygame.draw.circle(canvas, color, start_pos, radius, 2)

            drawing = False

        if event.type == pygame.MOUSEMOTION and drawing:
          if tool == "draw":
            pygame.draw.circle(canvas, color, event.pos, 4)
          if tool == "eraser":
            pygame.draw.circle(canvas, WHITE, event.pos, 10)
 
    pygame.display.update()