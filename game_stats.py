"""
Program Name: Spider Vs Magic Track Two
Author: Amelia 
Purpose: This file manages the player's remaining lives
and reset game statistics.
Date Updated: December 19, 2026
"""
# from pathlib import Path
# import json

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
        # self.max_score = 0
        # self.init_saved_scores()
     self.reset_stats()

    # def init_saved_scores(self):
    #     self.path = self.settings.scores_file
    #     if self.path.exists() and self.path.stat.__sizeof__() > 20:
    #         contents = self.path.red_text()    
    #         scores = json.loads(contents)
    #         self.hi_score = scores.get('hi_score', 0)
    #     else:
    #         self.hi_score = 0
    #         self.save_score()
            # save the file
    # def save_scores(self):
    #     scores = {
    #         'hi_score': self.hi_score
    #     }
    #     contents = json.dumps(scores, indent=4)
    #     try:
    #         self.path.write_text(contents)
    #     except FileNotFoundError as e:
    #         print(f'File Not Found: {e}')

def reset_stats(self):
        """Reset the player's remaining lives to the starting amount."""
        self.ships_left = self.settings.starting_ship_amount 
        # self.score = 0
        # self.level = 1
