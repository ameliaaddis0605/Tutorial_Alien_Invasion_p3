"""
Program Name: Spider Vs Magic Track Two
Author: Amelia Addis
Purpose: This file creates, display, and control the movement
of the player's fire projectiles for the program.
Date Updated: December 19, 2026
"""
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
   from alien_invasion import AlienInvasion


class Bullet (Sprite):
     """Represent a fire projectile fired from the magic wand."""
   def __init__(self, game: 'AlienInvasion'):
        """Initialize the projectile's image, size, and position.

    Args:
        game: The main game instance.
    """
      super().__init__()
      self.screen = game.screen 
      self.settings = game.settings

      self.image = pygame.image.load(self.settings.bullet_file)
      self.image = pygame.transform.scale(self.image,
                (self.settings.bullet_w, self.settings.bullet_h)
                )    
      self.rect = self.image.get_rect()
      self.rect.midtop = game.ship.rect.midtop
      self.y = float(self.rect.y)

   def update(self):
       """Move the fire projectile upward at the specified speed."""
      self.y -= self.settings.bullet_speed
      self.rect.y = self.y

   def draw_bullet(self):
       """Display the fire projectile on the game screen."""
      self.screen.blit(self.image, self.rect)
