#!/usr/bin/env python3
"""
Classic Snake Game implemented in Python using Pygame.
Use arrow keys to control the snake. Eat the red food to grow and score points.
Game ends when snake hits the wall or itself.
"""

import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
DARK_GREEN = (0, 200, 0)

# Game settings
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
BLOCK_SIZE = 20
SNAKE_SPEED = 10

# Directions
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class Snake:
    """Represents the snake in the game."""

    def __init__(self):
        """Initialize the snake at the center of the screen."""
        self.body = [(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2)]
        self.direction = RIGHT
        self.grow_pending = False

    def move(self):
        """Move the snake in the current direction."""
        head_x, head_y = self.body[0]
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x * BLOCK_SIZE, head_y + dir_y * BLOCK_SIZE)

        self.body.insert(0, new_head)

        if not self.grow_pending:
            self.body.pop()
        else:
            self.grow_pending = False

    def change_direction(self, new_direction):
        """Change snake direction, preventing 180-degree turns."""
        # Prevent moving in opposite direction
        if (self.direction[0] * -1, self.direction[1] * -1) != new_direction:
            self.direction = new_direction

    def grow(self):
        """Mark that the snake should grow on next move."""
        self.grow_pending = True

    def check_collision(self):
        """Check if snake has collided with walls or itself."""
        head_x, head_y = self.body[0]

        # Check wall collision
        if (head_x < 0 or head_x >= WINDOW_WIDTH or
            head_y < 0 or head_y >= WINDOW_HEIGHT):
            return True

        # Check self collision
        if self.body[0] in self.body[1:]:
            return True

        return False

    def draw(self, surface):
        """Draw the snake on the game surface."""
        for i, segment in enumerate(self.body):
            color = GREEN if i == 0 else DARK_GREEN
            pygame.draw.rect(surface, color,
                           (segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE))


class Food:
    """Represents the food in the game."""

    def __init__(self):
        """Initialize food at a random position."""
        self.position = self.random_position()

    def random_position(self):
        """Generate a random position for the food."""
        x = random.randint(0, (WINDOW_WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        y = random.randint(0, (WINDOW_HEIGHT - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        return (x, y)

    def respawn(self, snake_body):
        """Respawn food at a new position not occupied by snake."""
        while True:
            self.position = self.random_position()
            if self.position not in snake_body:
                break

    def draw(self, surface):
        """Draw the food on the game surface."""
        pygame.draw.rect(surface, RED,
                        (self.position[0], self.position[1], BLOCK_SIZE, BLOCK_SIZE))


class Game:
    """Main game class that manages the game loop and state."""

    def __init__(self):
        """Initialize the game."""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)
        self.reset()

    def reset(self):
        """Reset the game to initial state."""
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_over = False

    def handle_events(self):
        """Handle user input events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_SPACE:
                        self.reset()
                    elif event.key == pygame.K_ESCAPE:
                        return False
                else:
                    if event.key == pygame.K_UP:
                        self.snake.change_direction(UP)
                    elif event.key == pygame.K_DOWN:
                        self.snake.change_direction(DOWN)
                    elif event.key == pygame.K_LEFT:
                        self.snake.change_direction(LEFT)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.change_direction(RIGHT)
                    elif event.key == pygame.K_ESCAPE:
                        return False

        return True

    def update(self):
        """Update game state."""
        if not self.game_over:
            self.snake.move()

            # Check for food collision
            if self.snake.body[0] == self.food.position:
                self.snake.grow()
                self.food.respawn(self.snake.body)
                self.score += 10

            # Check for game over
            if self.snake.check_collision():
                self.game_over = True

    def draw(self):
        """Draw all game elements."""
        self.screen.fill(BLACK)

        if not self.game_over:
            self.snake.draw(self.screen)
            self.food.draw(self.screen)

            # Draw score
            score_text = self.font.render(f"Score: {self.score}", True, WHITE)
            self.screen.blit(score_text, (10, 10))
        else:
            # Draw game over screen
            game_over_text = self.font.render("GAME OVER!", True, RED)
            score_text = self.font.render(f"Final Score: {self.score}", True, WHITE)
            restart_text = self.font.render("Press SPACE to restart or ESC to quit", True, WHITE)

            self.screen.blit(game_over_text,
                           (WINDOW_WIDTH // 2 - game_over_text.get_width() // 2,
                            WINDOW_HEIGHT // 2 - 50))
            self.screen.blit(score_text,
                           (WINDOW_WIDTH // 2 - score_text.get_width() // 2,
                            WINDOW_HEIGHT // 2))
            self.screen.blit(restart_text,
                           (WINDOW_WIDTH // 2 - restart_text.get_width() // 2,
                            WINDOW_HEIGHT // 2 + 50))

        pygame.display.flip()

    def run(self):
        """Main game loop."""
        running = True

        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(SNAKE_SPEED)

        pygame.quit()
        sys.exit()


def main():
    """Entry point for the game."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
