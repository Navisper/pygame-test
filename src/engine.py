"""
Main game engine module.
"""
import pygame
import sys
from config.settings import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, TITLE,
    BLACK, SKY_BLUE, STATE_MENU, STATE_PLAYING, STATE_PAUSED
)
from src.entities.player import Player
from src.entities.platform import Platform


class Game:
    """Main game engine that manages the game loop, state, and rendering."""

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = STATE_PLAYING

        self.all_sprites = pygame.sprite.Group()
        self.platforms = pygame.sprite.Group()

        self._setup_level()

    def _setup_level(self):
        """Initialize level elements."""
        # Create player
        self.player = Player(100, SCREEN_HEIGHT - 150)
        self.all_sprites.add(self.player)

        # Create platforms
        ground = Platform(0, SCREEN_HEIGHT - 40, SCREEN_WIDTH)
        self.platforms.add(ground)
        self.all_sprites.add(ground)

        # Add some platforms
        platform_data = [
            (200, SCREEN_HEIGHT - 120, 150),
            (450, SCREEN_HEIGHT - 200, 150),
            (100, SCREEN_HEIGHT - 280, 150),
            (600, SCREEN_HEIGHT - 300, 150),
        ]

        for x, y, width in platform_data:
            platform = Platform(x, y, width)
            self.platforms.add(platform)
            self.all_sprites.add(platform)

    def handle_events(self):
        """Process input events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if self.state == STATE_PLAYING:
                        self.state = STATE_PAUSED
                    elif self.state == STATE_PAUSED:
                        self.state = STATE_PLAYING

                if self.state == STATE_PLAYING:
                    if event.key == pygame.K_SPACE:
                        self.player.jump()

    def update(self):
        """Update game state."""
        if self.state == STATE_PLAYING:
            # Get pressed keys for continuous movement
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                self.player.move_left()
            elif keys[pygame.K_RIGHT]:
                self.player.move_right()
            else:
                self.player.stop()

            # Update entities
            self.all_sprites.update(self.platforms)

            # Check if player fell off screen
            if self.player.rect.top > SCREEN_HEIGHT:
                self._reset_player()

    def _reset_player(self):
        """Reset player to starting position."""
        self.player.rect.x = 100
        self.player.rect.y = SCREEN_HEIGHT - 150
        self.player.velocity_y = 0

    def draw(self):
        """Render all elements and update display."""
        self.screen.fill(SKY_BLUE)
        self.all_sprites.draw(self.screen)

        # Draw pause overlay
        if self.state == STATE_PAUSED:
            font = pygame.font.Font(None, 74)
            text = font.render("PAUSED", True, BLACK)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(text, text_rect)

        pygame.display.flip()

    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

        self.quit()

    def quit(self):
        """Clean up and exit."""
        pygame.quit()
        sys.exit()
