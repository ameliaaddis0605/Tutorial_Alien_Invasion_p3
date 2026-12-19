"""
Program Name: Spider Vs Magic Track Two
Author: Amelia
Purpose: This program manages the enemy spiders' appearance,
movement, direction, and screen boundaries.
Date Updated: December 19, 2026
"""
import pygame
from pygame.sprite import Sprite
from typing import TYPE_CHECKING

if TYPE_CHECKING:
   from alien_fleet import AlienFleet


class Alien(Sprite):
   """Represent an enemy spider within the fleet."""
   def __init__(self, fleet: 'AlienFleet', x: float, y: float):
      """Initialize the spider's appearance and starting position.

    Args:
        fleet: The fleet that manages the spider.
        x: The starting horizontal position.
        y: The starting vertical position.
    """
      super().__init__()
      self.fleet = fleet
      self.screen = fleet.game.screen 
      self.boundaries = fleet.game.screen.get_rect()
      self.settings = fleet.game.settings

      self.image = pygame.image.load(self.settings.alien_file)
      self.image = pygame.transform.scale(self.image,
                (self.settings.alien_w, self.settings.alien_h)
                )
      self.original_image = self.image
      self.rect = self.image.get_rect()
      self.rect.x = x
      self.rect.y = y

      self.y = float(self.rect.y)
      self.x = float(self.rect.x)

   def update(self):
      """Update the spider's position based on fleet speed and direction."""
      temp_speed = self.settings.fleet_speed

      self.x += temp_speed * self.fleet.fleet_direction
      self.rect.x = self.x
      self.rect.y = self.y

   def check_edges(self):
       """Check whether the spider has reached a horizontal screen edge.
       Returns:
       bool: True if a screen edge is reached, otherwise False.
       """
       return (self.rect.right >= self.boundaries.right or self.rect.left <= self.boundaries.left)
     
   def flip_image(self):
       """Change the spider's appearance based on its movement direction."""

       if self.fleet.fleet_direction == -1:
           self.image = pygame.transform.flip(
               self.original_image, True, False
        )
       else:
           self.image = self.original_image

   def draw_alien(self):
       """Display the enemy spider on the game screen."""
       self.screen.blit(self.image, self.rect)







