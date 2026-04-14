"""
Game configuration settings.
"""

# Display
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
TITLE = "Platformer Game"

# Colors (RGB)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
SKY_BLUE = (135, 206, 235)

# Player settings
PLAYER_SPEED = 5
PLAYER_JUMP_FORCE = -12
PLAYER_GRAVITY = 0.6
PLAYER_WIDTH = 32
PLAYER_HEIGHT = 48
PLAYER_COLOR = BLUE

# Platform settings
PLATFORM_HEIGHT = 20
PLATFORM_COLOR = GREEN

# Game states
STATE_MENU = "menu"
STATE_PLAYING = "playing"
STATE_PAUSED = "paused"
STATE_GAME_OVER = "game_over"
