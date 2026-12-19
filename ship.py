"""
Program Name: Spider Vs Magic Track Two
Author: Amelia 
Purpose: This file manges the player's magic wand, movement,
display, and projectile firing.
Date Updated: December 19, 2026
"""
import pygame
from typing import TYPE_CHECKING

if TYPE_CHECKING:
   from alien_invasion import AlienInvasion 
   from arsenal import Arsenal

class Ship:
    """Manage the player's magic wand and its actions."""
  def __init__(self, game: 'AlienInvasion', arsenal: 'Arsenal'):
      """Initialize the player's magic wand and its attributes.

    Args:
        game: The main game instance.
        arsenal: The player's projectile manager.
    """
      self.game = game
      self.settings = game.settings
      self.screen = game.screen
      self.boundaries = self.screen.get_rect()

      self.image = pygame.image.load(self.settings.ship_file)
      self.image = pygame.transform.scale(self.image,
          (self.settings.ship_w, self.settings.ship_h)
          )   
       
      self.rect = self.image.get_rect()
      self._center_ship()
      self.moving_right = False
      self.moving_left = False
      self.arsenal = arsenal 

  def _center_ship(self):
      """Position the magic wand at the bottom center of the screen."""
      self.rect.midbottom = self.boundaries.midbottom
      self.x = float(self.rect.x)

  def update (self):
       """Update the magic wand's movement and active projectiles."""
     self._update_ship_movement()
     self.arsenal.update_arsenal()

  def _update_ship_movement(self):
      """Move the magic wand while keeping it within the screen boundaries."""
      temp_speed = self.settings.ship_speed
      if self.moving_right and self.rect.right < self.boundaries.right:
          self.x += temp_speed
      if self.moving_left and self.rect.left > self.boundaries.left:
          self.x -= temp_speed 

      self. rect.x = self.x
  
  def draw(self):
     """Display the magic wand and its active fire projectiles."""
    self.arsenal.draw()
    self.screen.blit(self.image, self.rect)

  def fire(self):
      """Attempt to fire a projectile from the magic wand.

    Returns:
        bool: True if a projectile is fired, otherwise False.
    """
     return self.arsenal.fire_bullet()

  # def check_collisions(self, other_group):
  #    if pygame.sprite.spritecollideany(self, other_group):
  #       self._center_ship()
  #       return True
  #    return False
