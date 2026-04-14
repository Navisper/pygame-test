"""
Player entity module.
"""
import pygame
from config.settings import (
    PLAYER_SPEED, PLAYER_JUMP_FORCE, PLAYER_GRAVITY,
    PLAYER_WIDTH, PLAYER_HEIGHT, PLAYER_COLOR
)


class Player(pygame.sprite.Sprite):
    """Player character with movement, jumping, and gravity."""

    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface([PLAYER_WIDTH, PLAYER_HEIGHT])
        self.image.fill(PLAYER_COLOR)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = False

    def update(self, platforms):
        """Update player position and handle collisions."""
        # Handle gravity
        self.velocity_y += PLAYER_GRAVITY

        # Move horizontally
        self.rect.x += self.velocity_x

        # Check horizontal collisions
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_x > 0:
                    self.rect.right = platform.rect.left
                elif self.velocity_x < 0:
                    self.rect.left = platform.rect.right

        # Move vertically
        self.rect.y += self.velocity_y
        self.on_ground = False

        # Check vertical collisions
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.velocity_y > 0:
                    self.rect.bottom = platform.rect.top
                    self.velocity_y = 0
                    self.on_ground = True
                elif self.velocity_y < 0:
                    self.rect.top = platform.rect.bottom
                    self.velocity_y = 0

    def jump(self):
        """Make the player jump if on the ground."""
        if self.on_ground:
            self.velocity_y = PLAYER_JUMP_FORCE

    def move_left(self):
        """Move the player left."""
        self.velocity_x = -PLAYER_SPEED

    def move_right(self):
        """Move the player right."""
        self.velocity_x = PLAYER_SPEED

    def stop(self):
        """Stop horizontal movement."""
        self.velocity_x = 0
