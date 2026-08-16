import pygame
import random
import sys

pygame.init()
pygame.display.set_caption("Snake Game")

# Window configuration
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CELL_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // CELL_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // CELL_SIZE
FPS = 12

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
DARK_GRAY = (40, 40, 40)
GREEN = (0, 200, 0)
LIGHT_GREEN = (140, 255, 140)
RED = (200, 0, 0)
YELLOW = (230, 230, 0)
BLUE = (50, 150, 255)

DISPLAY = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
CLOCK = pygame.time.Clock()
FONT_MAIN = pygame.font.Font(None, 36)
FONT_BIG = pygame.font.Font(None, 72)
FONT_SMALL = pygame.font.Font(None, 24)


class Snake:
    def __init__(self):
        self.body = [
            (GRID_WIDTH // 2, GRID_HEIGHT // 2),
            (GRID_WIDTH // 2 - 1, GRID_HEIGHT // 2),
            (GRID_WIDTH // 2 - 2, GRID_HEIGHT // 2),
        ]
        self.direction = (1, 0)
        self.grow_pending = False

    def move(self):
        head_x, head_y = self.body[0]
        dx, dy = self.direction
        new_head = ((head_x + dx) % GRID_WIDTH, (head_y + dy) % GRID_HEIGHT)

        if self.grow_pending:
            self.body.insert(0, new_head)
            self.grow_pending = False
        else:
            self.body.pop()
            self.body.insert(0, new_head)

    def turn(self, direction):
        opposite = (-self.direction[0], -self.direction[1])
        if direction != opposite:
            self.direction = direction

    def grow(self):
        self.grow_pending = True

    def collides_with_self(self):
        return self.body[0] in self.body[1:]


class Food:
    def __init__(self):
        self.position = self._random_position([])

    def _random_position(self, blocked_positions):
        while True:
            position = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1),
            )
            if position not in blocked_positions:
                return position

    def place(self, blocked_positions):
        self.position = self._random_position(blocked_positions)


def draw_grid():
    for x in range(0, WINDOW_WIDTH, CELL_SIZE):
        pygame.draw.line(DISPLAY, DARK_GRAY, (x, 0), (x, WINDOW_HEIGHT))
    for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
        pygame.draw.line(DISPLAY, DARK_GRAY, (0, y), (WINDOW_WIDTH, y))


def draw_snake(snake):
    for i, segment in enumerate(snake.body):
        x, y = segment
        rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
        color = LIGHT_GREEN if i == 0 else GREEN
        pygame.draw.rect(DISPLAY, color, rect)
        pygame.draw.rect(DISPLAY, DARK_GRAY, rect, 1)


def draw_food(food):
    x, y = food.position
    rect = pygame.Rect(x * CELL_SIZE, y * CELL_SIZE, CELL_SIZE, CELL_SIZE)
    pygame.draw.rect(DISPLAY, RED, rect)
    pygame.draw.rect(DISPLAY, DARK_GRAY, rect, 1)


def draw_score(score, high_score):
    score_text = FONT_MAIN.render(f"Score: {score}", True, WHITE)
    high_score_text = FONT_MAIN.render(f"High Score: {high_score}", True, YELLOW)
    DISPLAY.blit(score_text, (16, 16))
    DISPLAY.blit(high_score_text, (WINDOW_WIDTH - high_score_text.get_width() - 16, 16))


def show_message(title, lines):
    DISPLAY.fill(BLACK)
    title_surface = FONT_BIG.render(title, True, BLUE)
    DISPLAY.blit(
        title_surface,
        ((WINDOW_WIDTH - title_surface.get_width()) // 2, WINDOW_HEIGHT // 4),
    )

    for i, line in enumerate(lines):
        line_surface = FONT_SMALL.render(line, True, WHITE)
        DISPLAY.blit(
            line_surface,
            (
                (WINDOW_WIDTH - line_surface.get_width()) // 2,
                WINDOW_HEIGHT // 2 + i * 32,
            ),
        )

    pygame.display.flip()


def handle_input(snake):
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                snake.turn((0, -1))
            elif event.key == pygame.K_DOWN:
                snake.turn((0, 1))
            elif event.key == pygame.K_LEFT:
                snake.turn((-1, 0))
            elif event.key == pygame.K_RIGHT:
                snake.turn((1, 0))
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()


def start_screen():
    show_message(
        "Snake",
        [
            "Use arrow keys to control the snake.",
            "Eat the red food to grow.",
            "Press ENTER to start.",
            "Press ESC to quit.",
        ],
    )

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
        CLOCK.tick(FPS)


def game_over_screen(score, high_score):
    show_message(
        "Game Over",
        [
            f"Score: {score}",
            f"High Score: {high_score}",
            "Press ENTER to play again.",
            "Press ESC to quit.",
        ],
    )

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
        CLOCK.tick(FPS)


def run_game():
    snake = Snake()
    food = Food()
    score = 0
    high_score = 0
    food.place(snake.body)

    start_screen()

    while True:
        handle_input(snake)
        snake.move()

        if snake.collides_with_self():
            high_score = max(high_score, score)
            game_over_screen(score, high_score)
            snake = Snake()
            food.place(snake.body)
            score = 0
            continue

        if snake.body[0] == food.position:
            snake.grow()
            score += 10
            food.place(snake.body)

        DISPLAY.fill(BLACK)
        draw_grid()
        draw_snake(snake)
        draw_food(food)
        draw_score(score, high_score)

        pygame.display.flip()
        CLOCK.tick(FPS)


if __name__ == "__main__":
    run_game()
