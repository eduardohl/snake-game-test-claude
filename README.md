# Snake Game

A classic Snake game implemented in Python using Pygame.

## Description

Control the snake using arrow keys to eat food and grow longer. The game ends when the snake hits the wall or collides with itself. Try to achieve the highest score possible!

## Features

- Classic snake gameplay
- Score tracking
- Smooth controls with arrow keys
- Game over screen with restart option
- Clean, simple graphics

## Requirements

- Python 3.6 or higher
- Pygame library

## Installation

1. Clone this repository or download the files

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## How to Play

1. Run the game:
```bash
python snake_game.py
```

2. Use the arrow keys to control the snake:
   - **UP Arrow**: Move up
   - **DOWN Arrow**: Move down
   - **LEFT Arrow**: Move left
   - **RIGHT Arrow**: Move right

3. Eat the red food to grow longer and increase your score

4. Avoid hitting the walls or your own body

5. When game over:
   - Press **SPACE** to restart
   - Press **ESC** to quit

## Game Rules

- Each food eaten gives you 10 points
- The snake grows longer with each food eaten
- The game ends if the snake hits the wall or itself
- You cannot reverse direction (e.g., can't go left if moving right)

## Controls Summary

| Key | Action |
|-----|--------|
| Arrow Keys | Move snake |
| ESC | Quit game |
| SPACE | Restart after game over |

## Customization

You can modify the following settings in `snake_game.py`:

- `WINDOW_WIDTH` and `WINDOW_HEIGHT`: Change game window size
- `BLOCK_SIZE`: Change the size of snake segments and food
- `SNAKE_SPEED`: Adjust game difficulty (higher = faster)
- Colors: Modify the RGB values at the top of the file

Enjoy the game!
