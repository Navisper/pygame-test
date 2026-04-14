"""
Platformer Game - Main Entry Point

A base platformer game built with Pygame.

Controls:
    - Arrow Left/Right: Move player
    - Space: Jump
    - ESC: Pause/Unpause

Usage:
    python main.py
"""
from src.engine import Game


def main():
    """Initialize and run the game."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
