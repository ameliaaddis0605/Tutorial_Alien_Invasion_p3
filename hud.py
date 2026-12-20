"""
Program Name: Spider Vs Magic Track Two
Author: Amelia Addis
Purpose: This file displays the player's scores, remaining lives,
level, and customized thematic HUD.
Date Updated: December 19, 2026
"""
import pygame
# from alien_invasion import AlienInvasion
# from typing import TYPE_CHECKING

# if TYPE_CHECKING:


class HUD:
    """Manage and display the game's themed heads-up display."""

   def __init__(self,game):
       """Initialize the HUD, font, and game statistics."""
       self.game = game
       self.settings = game.settings
       self.screen = game.screen
       self.boundaries = game.screen.get_rect()
       self.game_stats = game.game_stats
       
       self.font = pygame.font.SysFont(
           "Georgia", self.settings.HUD_font_size
       )
       
       self.padding = 20
       self.update_scores()
       self.setup_life_image()
       self.update_level()


   def _setup_life_image(self):
        """Load and resize the magic wand image for remaining lives."""
    
        self.life_image = pygame.image.load(
            self.settings.ship_file
        )

        self.life_image = pygame.transform.scale(
            self.life_image, (25, 35)
        )

        self.life_rect = self.life_image.get_rect()
       
   def update_scores(self):
       """Refresh the current, maximum, and high score displays."""
       
      self._update_score()
      self._update_max_score()
      self._update_hi_score()

   def _update_score(self):
       """Render and position the player's current score."""
       
        score_str = f'Score: {self.game_stats.score:,}'

        self.score_image = self.font.render(
            score_str, True, self.settings.text_color
        )

        self.score_rect = self.score_image.get_rect()
        self.score_rect.right = self.boundaries.right - self.padding
        self.score_rect.top = self.padding
    


   def _update_max_score(self):
      """Render and position the highest score of the current session."""

        max_score_str = f'Best Score: {self.game_stats.max_score:,}'

        self.max_score_image = self.font.render(
            max_score_str, True, self.settings.text_color
        )

        self.max_score_rect = self.max_score_image.get_rect()
        self.max_score_rect.right = self.boundaries.right - self.padding
        self.max_score_rect.top = self.score_rect.bottom + 10

    
   def _update_hi_score(self):
      """Render the all-time high score at the top center."""

        hi_score_str = f'High Score: {self.game_stats.hi_score:,}'

        self.hi_score_image = self.font.render(
            hi_score_str, True, self.settings.text_color
        )

        self.hi_score_rect = self.hi_score_image.get_rect()
        self.hi_score_rect.midtop = (
            self.boundaries.centerx, self.padding
        )

   def update_level(self):
       """Render and position the player's current level."""

        level_str = f'Level: {self.game_stats.level}'

        self.level_image = self.font.render(
            level_str, True, self.settings.text_color
        )

        self.level_rect = self.level_image.get_rect()
        self.level_rect.left = self.padding
        self.level_rect.top = (
            self.padding + self.life_rect.height + 10
        )

    
   def _draw_lives(self):
      """Display a magic wand icon for each remaining life."""

        current_x = self.padding
        current_y = self.padding

        for _ in range(self.game_stats.ships_left):
            self.screen.blit(
                self.life_image, (current_x, current_y)
            )

            current_x += self.life_rect.width + 10

    def _draw_background(self):
        """Draw a themed background panel behind the HUD."""

        pygame.draw.rect(
            self.screen,
            (43, 27, 61),
            (0, 0, self.settings.screen_w, 100)
        )

        pygame.draw.line(
            self.screen,
            (185, 154, 100),
            (0, 100),
            (self.settings.screen_w, 100),
            2
        )

   def draw(self):
       """Display the HUD background and all player statistics."""

        self._draw_background()

        self.screen.blit(self.hi_score_image, self.hi_score_rect)
        self.screen.blit(self.max_score_image, self.max_score_rect)
        self.screen.blit(self.score_image, self.score_rect)
        self.screen.blit(self.level_image, self.level_rect)

        self._draw_lives()
