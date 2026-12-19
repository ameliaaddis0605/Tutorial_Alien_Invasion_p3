"""
Program Name: Spider Vs Magic Track Two
Author: Amelia
Purpose: The file manages spider fleet formation, movement,
directional changes, and collision detection.
Date Updated: December 19, 2026
"""

import pygame
from typing import TYPE_CHECKING
from alien import Alien

if TYPE_CHECKING:
   from alien_invasion import AlienInvasion 



class AlienFleet:
   """Manage the creation and behavior of the enemy spider fleet."""

   def __init__(self,game: 'AlienInvasion'):
      """Initialize the spider fleet and its movement settings.

Args:
    game: The main game instance.
"""
      self.game = game 
      self.settings = game.settings 
      self.fleet = pygame.sprite.Group()
      self.fleet_direction = self.settings.fleet_direction
      self.fleet_drop_speed = self.settings.fleet_drop_speed

      # self.create_fleet()

   def create_fleet(self):
     """Create a diamond-shaped fleet of enemy spiders."""
     self.fleet_direction = self.settings.fleet_direction
     alien_w = self.settings.alien_w
     alien_h = self.settings.alien_h
     screen_w = self.settings.screen_w
     screen_h = self.settings.screen_h
     rows = [1, 3, 5, 7, 5, 3, 1]

     spacing_x = alien_w * 2
     spacing_y = alien_h * 1.2

   for row, amount in enumerate(rows):
        x_offset = (screen_w - (amount - 1) * spacing_x - alien_w) / 2

        for col in range(amount):
            current_x = x_offset + col * spacing_x
            current_y = 40 + row * spacing_y

   self._create_alien(current_x, current_y)
    

   fleet_w, fleet_h = self.calculate_fleet_size(alien_w, screen_w, alien_h, screen_h)

   half_screen = self.settings.screen_h//2
   x_offset, y_offset = self.calculate_offsets(alien_w, alien_h, screen_w, fleet_w, fleet_h, half_screen)
     
   self._create_rectangle_fleet(alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset)

   def _create_rectangle_fleet(self, alien_w, alien_h, fleet_w, fleet_h, x_offset, y_offset):
       for row in range(fleet_h):
          for col in range(fleet_w):
              current_x = alien_w * col + x_offset
              current_y = alien_h * row + y_offset
              if col % 2 == 0 or row % 2 == 0:
                continue
              self._create_alien(current_x, current_y)

   def calculate_offsets(self, alien_w, alien_h, screen_w, fleet_w, fleet_h, half_screen):
       fleet_horizontal_space = fleet_w * alien_w 
       fleet_vertical_space = fleet_h * alien_h
       x_offset = int((screen_w -fleet_horizontal_space)//2)
       y_offset = int((half_screen -fleet_vertical_space)//2)
       return x_offset,y_offset

   def calculate_fleet_size(self, alien_w, screen_w, alien_h, screen_h):
       fleet_w = (screen_w//alien_w)
       fleet_h = ((screen_h / 2)//alien_h)

       if fleet_w % 2 == 0:
          fleet_w -= 1
       else:
          fleet_w -= 2

       if fleet_h % 2 == 0:
           fleet_h -= 1

       else: fleet_h -= 2



       return int(fleet_w), int(fleet_h)
   
   def _create_alien(self, current_x: int, current_y: int):
      """Create a spider and add it to the fleet.
      Args:
      current_x: The spider's horizontal starting position.
      current_y: The spider's vertical starting position.
      """
      new_alien = Alien(self, current_x, current_y)

      self.fleet.add(new_alien)

   def _check_fleet_edges(self):
       """Reverse and drop the fleet when a spider reaches a screen edge."""
   alein: Alien
   for alien in self.fleet:
         if alien.check_edges():
            self._drop_alien_fleet()
            self.fleet_direction *= -1
            
            for spider in self.fleet:
                spider.flip_image()
            break  

   def _drop_alien_fleet(self):
      """Move all spiders downward by the specified drop speed."""
      for alien in self.fleet:
         alien.y += self.fleet_drop_speed

   def update_fleet (self):
      """Check fleet boundaries and update spider movement."""
      self._check_fleet_edges()
      self.fleet.update()

   def draw(self):
      """Display all active spiders on the game screen."""
      alien: 'Alien'
      for alien in self.fleet:
           alien.draw_alien()

   def check_collisions(self, other_group):
      """Detect collisions between spiders and player projectiles.
      Args: other_group: The group of active player projectiles.
      Returns:
      dict: Colliding spiders and their associated projectiles."""
      return pygame.sprite.groupcollide(self.fleet, other_group, True, True)

   def check_fleet_bottom(self):
      """Check whether any spider has reached the bottom of the screen."""
      alien: Alien
      for alien in self.fleet:
         if alien.rect.bottom >= self.settings.screen_h:
            return True
            
      return False

   def check_destroyed_status(self):
      """Determine whether the entire spider fleet has been destroyed.
      Returns:
    bool: True if no spiders remain, otherwise False. """
      return not self.fleet
      






