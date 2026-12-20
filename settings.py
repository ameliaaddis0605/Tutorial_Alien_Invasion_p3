"""
Program Name: Spider Vs Magic Track Two
Author: Amelia Addis
Purpose: This file manages the main programs settings and custom asset paths
Starter Code Links:
Date Updated: December 19, 2026
"""
from pathlib import Path
class Settings:
    
    """Manage the game's display, assets, and player settings."""
    def __init__(self):
      """Initialize the game's display dimensions and custom assets."""
      self.name: str = 'Spider Vs Magic Track Two'
      self.screen_w = 1200
      self.screen_h = 800
      self.FPS = 60 
      self.bg_file = Path.cwd() / 'Assets' / 'images' / 'spiderbackground.jpg'
      self.difficulty_scale = 2.0
      self.scores_file = Path.cwd() / 'Assets' / 'file' / 'scores.json'

      self.ship_file = Path.cwd() / 'Assets' / 'images' / 'magic-wand.png'
      self.ship_w = 40
      self.ship_h = 60
    
      self.bullet_file = Path.cwd() / 'Assets' / 'images' / 'fire.png'
      self.laser_sound = Path.cwd() / 'Assets' / 'sound' / 'magic-shoot.mp3'
      self.impact_sound = Path.cwd() / 'Assets' / 'sound' / 'magic-impact.mp3'
    

      self.alien_file = Path.cwd() / 'Assets' / 'images' / 'spider.png'
      self.alien_w = 70
      self.alien_h = 70
      self.fleet_direction = 1
    
    


      self.button_w = 280
      self.button_h = 70
      self.button_font_size = 32
    
      self.button_color = (83, 51, 110)

      self.text_color = (234, 211, 160)
      self.button_hover_color = (120, 78, 155)
      self.button_border_color = (185, 154, 100)
      self.HUD_font_size = 24
      self.font_file = Path.cwd() / 'Assets' / 'Fonts' / 'Georgia' / 'georgia.ttf'
      self.button_sound = Path.cwd() / 'Assets' / 'sound' / 'buttonsound.mp3'
      self.background_music = Path.cwd() / 'Assets' / 'sound' / 'magicalbgm.mp3'
      self.endgame_music = Path.cwd() / 'Assets' / 'sound' / 'sadbgm.mp3'


    def initialize_dynamic_settings(self):
      """Initialize the ship movement and laser settings."""
      self.ship_speed = 5
      self.starting_ship_amount = 3

      self.bullet_w = 25
      self.bullet_h = 80
      self.bullet_speed = 7
      self.bullet_amount = 5

      self.fleet_speed = 2
      self.fleet_drop_speed = 40 
      self.alien_points = 50

    def increase_difficulty(self):
      """Increase movement speeds as the player progresses."""
      self.ship_speed *= self.difficulty_scale 
      self.bullet_speed *= self.difficulty_scale
      self.fleet_speed *= self.difficulty_scale
