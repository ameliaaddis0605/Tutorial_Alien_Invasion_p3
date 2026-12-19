"""
Program Name: Spider Vs Magic Track Two
Author: Amelia Addis
Purpose: This file manages the creation, movement, display, and
removal of the player's fire projectiles.
Date Updated: December 19, 2026
"""
import pygame
from typing import TYPE_CHECKING
from bullet import Bullet

if TYPE_CHECKING:
   from alien_invasion import AlienInvasion
   

class Arsenal:
    """Manage the player's fire projectiles."""
    def __init__ (self, game: 'AlienInvasion'):
        """Initialize the arsenal using the game's settings.

    Args:
        game: The main game instance.
    """
        self.game = game 
        self.settings = game.settings
        self.arsenal = pygame.sprite.Group()

    def update_arsenal(self):
       """Update projectile movement and remove offscreen projectiles."""
        self.arsenal.update()
        self._remove_bullets_offscreen()
        
    def _remove_bullets_offscreen(self):
       """Remove projectiles that travel past the top of the screen."""
        for bullet in self.arsenal.copy():
            if bullet.rect.bottom <= 0:
             self.arsenal.remove(bullet)

    def draw(self):
       """Draw all active fire projectiles on the game screen."""
        for bullet in self.arsenal:
            bullet.draw_bullet()

    def fire_bullet(self):
        """Create a new projectile if the projectile limit is not reached.

    Returns:
        bool: True if a projectile is fired, otherwise False.
    """
        if len(self.arsenal) < self.settings.bullet_amount:
            new_bullet = Bullet(self.game)
            self.arsenal.add(new_bullet)
            return True 
        return False 
