"""
Platform entity module.
"""
import pygame
from config.settings import PLATFORM_HEIGHT, PLATFORM_COLOR


class Platform(pygame.sprite.Sprite):
    """Static platform that players can stand on."""

    def __init__(self, x, y, width, height=None, color=None):
        super().__init__()
        self.image = pygame.Surface([width, height or PLATFORM_HEIGHT])
        self.image.fill(color or PLATFORM_COLOR)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
