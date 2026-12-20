"""
Program Name: Spider Vs Magic Track Two
Author: Amelia 
Purpose: This file manages the player's remaining lives
and reset game statistics.
Date Updated: December 19, 2026
"""

import json

from typing import TYPE_CHECKING

if TYPE_CHECKING:
   from alien_invasion import AlienInvasion 


class GameStats():
     """Track and manage the player's remaining lives."""
    
     def __init__(self, game: 'AlienInvasion'):
          """Initialize the player's game statistics.
          Args:
          game: The main game instance."""
          self.game = game 
          self.settings = game.settings
          self.max_score = 0
          self.init_saved_scores()
          self.reset_stats()

     def init_saved_scores(self):
        """Load the saved high score or initialize a new score file."""

        self.path = self.settings.scores_file
        self.hi_score = 0

        if self.path.exists():
            try:
                contents = self.path.read_text()
                scores = json.loads(contents)
                self.hi_score = scores.get('hi_score', 0)

            except (json.JSONDecodeError, OSError):
                self.hi_score = 0
        else:
            self.save_scores()
           
     def save_scores(self):
        """Save the player's all-time high score to a JSON file."""

        scores = {
            'hi_score': self.hi_score
        }

        contents = json.dumps(scores, indent=4)

        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(contents)

        except OSError as e:
            print(f'Unable to save scores: {e}')

     def reset_stats(self):
        """Reset the player's lives, current score, and level."""

        self.ships_left = self.settings.starting_ship_amount
        self.score = 0
        self.level = 1
   
     def update(self, collisions):
        """Update the player's current, maximum, and high scores."""

        self._update_score(collisions)
        self._update_max_score()
        self._update_hi_score()

     def _update_score(self, collisions):
        """Award points for each destroyed spider."""
        for alien in collisions:
            self.score += self.settings.alien_points
           
     def _update_max_score(self):
        """Update the highest score achieved during the current session."""

        if self.score > self.max_score:
            self.max_score = self.score

     def _update_hi_score(self):
        """Update and save the all-time high score."""

        if self.score > self.hi_score:
            self.hi_score = self.score
            self.save_scores()
           
     def update_level(self):
      """Increase the player's level after destroying the fleet."""

      self.level += 1
