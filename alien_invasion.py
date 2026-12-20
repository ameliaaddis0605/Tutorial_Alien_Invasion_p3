"""
Program Name: Spider VS Magic - Track Two
Author: Amelia Addis
Purpose: This file is where the main game is combined together 
Date Updated: December 19, 2026
"""
import sys
import pygame
from settings import Settings
from game_stats import GameStats
from ship import Ship
from arsenal import Arsenal
from alien_fleet import AlienFleet
from time import sleep
from button import Button 
from hud import HUD

class AlienInvasion:
  """Manage the main game and its gameplay components."""
  
  def __init__(self):
      """Initialize the game window, settings, assets, player, and spider fleet."""
      pygame.init()
      self.settings = Settings()
      self.settings.initialize_dynamic_settings()
      

      self.screen = pygame.display.set_mode(
          (self.settings.screen_w,self.settings.screen_h)
          )
      pygame.display.set_caption(self.settings.name)

      self.bg = pygame.image.load(self.settings.bg_file)
      self.bg = pygame.transform.scale(self.bg, 
          (self.settings.screen_w, self.settings.screen_h)
          )
      
      self.game_stats = GameStats(self)
      self.HUD = HUD(self)
      self.running = True
      self.clock = pygame.time.Clock()

      pygame.mixer.init()
      self.laser_sound = pygame.mixer.Sound(self.settings.laser_sound)
      self.laser_sound.set_volume(0.7)

      self.impact_sound = pygame.mixer.Sound(self.settings.impact_sound)
      self.impact_sound.set_volume(0.7)



      self.ship = Ship(self, Arsenal(self))
      self.alien_fleet = AlienFleet(self)

      self.play_button = Button(self, 'Cast Magic')
      self.game_active = False
      self.game_over = False
      self.title_font = pygame.font.SysFont("Georgia", 48)
      self.menu_font = pygame.font.SysFont("Georgia", 24)

      pygame.mouse.set_visible(True)

  def run_game(self):
      """Run the main game loop and update active game elements."""

      while self.running:
          self._check_events()

          if self.game_active:
              self.ship.update()
              self.alien_fleet.update_fleet()
              self._check_collisions()

          self._update_screen()
          self.clock.tick(self.settings.FPS)
  def _play_background_music(self):
     """Play continuous background music during active gameplay."""

     pygame.mixer.music.stop()
     pygame.mixer.music.load(self.settings.background_music)
     pygame.mixer.music.set_volume(0.4)
     pygame.mixer.music.play(-1)

  def _play_endgame_music(self):
      """Play continuous endgame music after the player loses."""

      pygame.mixer.music.stop()
      pygame.mixer.music.load(self.settings.endgame_music)
      pygame.mixer.music.set_volume(0.5)
      pygame.mixer.music.play(-1)

  def _check_collisions(self):
      """Detect collisions between the player, spiders, and projectiles."""
    # check collisions for ship
      if self.ship.check_collisions(self.alien_fleet.fleet):
          self._check_game_status()
          return

      if self.alien_fleet.check_fleet_bottom():
          self._check_game_status()
          return

      collisions = self.alien_fleet.check_collisions(
          self.ship.arsenal.arsenal
      )

      if collisions:
          self.impact_sound.play()
          self.impact_sound.fadeout(500)
          self.game_stats.update(collisions)
          self.HUD.update_scores()

      if self.alien_fleet.check_destroyed_status():
          self._reset_level()
          self.settings.increase_difficulty()
          self.game_stats.update_level()
          self.HUD.update_level()
          
  def _reset_level(self):
      """Clear projectiles, recreate the fleet, and center the player."""

      self.ship.arsenal.arsenal.empty()
      self.alien_fleet.fleet.empty()
      self.alien_fleet.create_fleet()
      self.ship._center_ship()

  def restart_game(self):
      """Reset game statistics and begin a new game."""

      self.settings.initialize_dynamic_settings()
      self.game_stats.reset_stats()

      self.HUD.update_scores()
      self.HUD.update_level()

      self._reset_level()

      self.ship.moving_right = False
      self.ship.moving_left = False

      self.game_active = True
      self.game_over = False

      pygame.mouse.set_visible(False)
      self._play_background_music()
  def _draw_menu(self):
       """Display the themed starting or game-over menu."""

       panel = pygame.Rect(0, 0, 600, 350)
       panel.center = self.screen.get_rect().center

       pygame.draw.rect(
           self.screen, (43, 27, 61),
           panel, border_radius=15
      )

       pygame.draw.rect(
           self.screen, (185, 154, 100),
           panel, width=3, border_radius=15
      )

       if self.game_over:
          title = "Game Over"
          message = f"Final Score: {self.game_stats.score:,}"
          instructions = "Click to play again"

       else:
          title = "Spider VS Magic"
          message = "Arrow keys to move"
          instructions = "Space to cast magic"

       title_image = self.title_font.render(
          title, True, self.settings.text_color
      )

       title_rect = title_image.get_rect()
       title_rect.center = (panel.centerx, panel.top + 60)

       self.screen.blit(title_image, title_rect)

       message_image = self.menu_font.render(
          message, True, self.settings.text_color
      )

       message_rect = message_image.get_rect()
       message_rect.center = (panel.centerx, panel.bottom - 80)

       self.screen.blit(message_image, message_rect)

       instructions_image = self.menu_font.render(
          instructions, True, self.settings.text_color
      )

       instructions_rect = instructions_image.get_rect()
       instructions_rect.center = (
          panel.centerx, panel.bottom - 40
      )

       self.screen.blit(instructions_image, instructions_rect)

       self.play_button.draw()
  def _update_screen(self):
      """Display gameplay elements, HUD, and themed menus."""

      self.screen.blit(self.bg, (0, 0))

      if self.game_active:
          self.ship.draw()
          self.alien_fleet.draw()
          self.HUD.draw()

      else:
          self._draw_menu()

      pygame.display.flip()

  def _check_events(self):
      """Handle keyboard, mouse, and window events."""

      for event in pygame.event.get():

          if event.type == pygame.QUIT:
              self.running = False
              self.game_stats.save_scores()
              pygame.quit()
              sys.exit()

          elif event.type == pygame.KEYDOWN:
              self._check_keydown_events(event)

          elif event.type == pygame.KEYUP:
              self._check_keyup_events(event)

          elif event.type == pygame.MOUSEBUTTONDOWN:
              if event.button == 1:
                  self._check_button_clicked()

  def _check_button_clicked(self):
        """Start or restart the game when the play button is clicked."""

        mouse_pos = pygame.mouse.get_pos()

        if not self.game_active:
            if self.play_button.check_clicked(mouse_pos):
                self.restart_game()

  def _check_keyup_events(self,event):
       """Stop player movement when movement keys are released.
       Args:
       event: The keyboard event detected by Pygame.
       """
       if event.key == pygame.K_RIGHT:
               self.ship.moving_right = False
       elif event.key == pygame.K_LEFT:
            self.ship.moving_left = False


  def _check_keydown_events(self,event):
     """Handle player movement, projectile firing, and quitting.
     Args:
     event: The keyboard event detected by Pygame.
     """
     if event.key == pygame.K_q:
         self.running = False
         self.game_stats.save_scores()
         pygame.quit()
         sys.exit()

     if not self.game_active:
         return

     if event.key == pygame.K_RIGHT:
         self.ship.moving_right = True

     elif event.key == pygame.K_LEFT:
         self.ship.moving_left = True

     elif event.key == pygame.K_SPACE:
         if self.ship.fire():
             self.laser_sound.play()
             self.laser_sound.fadeout(250)

   
  def _check_game_status(self):
      """Subtract a life and determine whether gameplay should continue."""

      self.game_stats.ships_left -= 1

      if self.game_stats.ships_left > 0:
          self._reset_level()
          sleep(0.5)

      else:
          self.game_active = False
          self.game_over = True

          self.game_stats.save_scores()
          self.ship.arsenal.arsenal.empty()

          pygame.mouse.set_visible(True)
          self._play_endgame_music()
    
            
if __name__ == '__main__':
  ai = AlienInvasion()
  ai.run_game()
