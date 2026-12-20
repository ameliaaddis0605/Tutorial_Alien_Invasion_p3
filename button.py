import pygame.font

from typing import TYPE_CHECKING

if TYPE_CHECKING:
   from alien_invasion import AlienInvasion 

class Button:


    def __init__(self, game: 'AlienInvasion', msg):
       """Initialize the button's appearance, position, and sound."""

        self.game = game
        self.screen = game.screen
        self.boundaries = game.screen.get_rect()
        self.settings = game.settings

        self.font = pygame.font.SysFont(
            "Georgia", self.settings.button_font_size
        )

        self.rect = pygame.Rect(
            0, 0, self.settings.button_w,
            self.settings.button_h
        )

        self.rect.center = self.boundaries.center

        self.click_sound = pygame.mixer.Sound(
            self.settings.button_sound
        )
        self.click_sound.set_volume(0.7)

        self._prep_msg(msg)

    def _prep_msg(self, msg):
        """Render and center the button's text.""" 
        self.msg_image = self.font.render(
            msg, True, self.settings.text_color, None
        )

        self.msg_image_rect = self.msg_image.get_rect()
        self.msg_image_rect.center = self.rect.center

    def draw (self):
        """Draw the themed button with a border and hover effect."""

        mouse_pos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mouse_pos):
            color = self.settings.button_hover_color
        else:
            color = self.settings.button_color

        pygame.draw.rect(
            self.screen, color, self.rect,
            border_radius=12
        )

        pygame.draw.rect(
            self.screen, self.settings.button_border_color,
            self.rect, width=3, border_radius=12
        )

        self.screen.blit(
            self.msg_image, self.msg_image_rect
        )

    def check_clicked(self, mouse_pos):
        """Check whether the button was clicked and play its sound."""

        if self.rect.collidepoint(mouse_pos):
            self.click_sound.play()
            return True

        return False
