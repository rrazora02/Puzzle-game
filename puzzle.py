import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 600, 600
ROWS, COLS = 4, 4  # 4x4 grid
TILE_SIZE = WIDTH // COLS
FPS = 30

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
BLUE = (100, 149, 237)

FONT = pygame.font.SysFont("arial", 40)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Memory Puzzle Game 🧩")
numbers = list(range(1, (ROWS * COLS // 2) + 1)) * 2
random.shuffle(numbers)

tiles = []
for row in range(ROWS):
    for col in range(COLS):
        rect = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE, TILE_SIZE, TILE_SIZE)
        tiles.append({"rect": rect, "number": numbers.pop(), "revealed": False, "matched": False})

first_pick = None
second_pick = None
clock = pygame.time.Clock()

def draw_board():
    screen.fill(WHITE)
    for tile in tiles:
        rect = tile["rect"]
        if tile["revealed"] or tile["matched"]:
            text = FONT.render(str(tile["number"]), True, BLACK)
            text_rect = text.get_rect(center=rect.center)
            pygame.draw.rect(screen, BLUE, rect)
            screen.blit(text, text_rect)
        else:
            pygame.draw.rect(screen, GRAY, rect)
        pygame.draw.rect(screen, BLACK, rect, 2)

def check_match():
    global first_pick, second_pick
    if first_pick and second_pick:
        if first_pick["number"] == second_pick["number"]:
            first_pick["matched"] = True
            second_pick["matched"] = True
        else:
            pygame.time.wait(500)
            first_pick["revealed"] = False
            second_pick["revealed"] = False
        first_pick = None
        second_pick = None

def game_won():
    return all(tile["matched"] for tile in tiles)

running = True
while running:
    clock.tick(FPS)
    draw_board()
    pygame.display.flip()

    if game_won():
        screen.fill(WHITE)
        win_text = FONT.render("You Won! 🎉", True, BLACK)
        screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, HEIGHT // 2))
        pygame.display.flip()
        pygame.time.wait(2000)
        running = False

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            for tile in tiles:
                if tile["rect"].collidepoint(pos) and not tile["revealed"] and not tile["matched"]:
                    tile["revealed"] = True
                    if not first_pick:
                        first_pick = tile
                    elif not second_pick:
                        second_pick = tile
                        check_match()

pygame.quit()
sys.exit()
