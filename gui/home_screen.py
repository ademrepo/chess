# Main menu of the chosen style: "Play" on top, followed by Settings / Change style / Quit.

import math

import pygame

from gui import theme
from gui.widgets import Button

MENU_W = 800

# The cat of the menu walks about: it stays in the middle (looking at us), walks to the right,
# turns round, comes back, stays, then does the same to the left. Each step is
# (seconds, start x, end x, direction): direction 0 = standing still, 1 = to the right, -1 = left.
RANGE = 320
PATROL = [(2.2, 0, 0, 0), (2.8, 0, RANGE, 1), (2.8, RANGE, 0, -1),
          (2.2, 0, 0, 0), (2.8, 0, -RANGE, -1), (2.8, -RANGE, 0, 1)]
STEPS_PER_SECOND = 3                          # bounces of the walk
BOUNCE_PX = 5


class HomeScreen:
    def __init__(self, app):
        self.app = app
        cx = theme.WIDTH // 2
        left_x = cx - MENU_W // 2
        play_y = 310
        row_y = play_y + 58 + 16

        self.buttons = [Button((left_x, play_y, MENU_W, 58), "Play",
                               lambda: app.goto("game"), theme.BTN_PRIMARY, 28)]
        small = (MENU_W - 2 * 16) // 3
        for i, (label, action) in enumerate((("Settings", lambda: app.goto("settings")),
                                             ("Change style", lambda: app.goto("style")),
                                             ("Quit", app.quit))):
            self.buttons.append(Button((left_x + i * (small + 16), row_y, small, 46), label,
                                       action, theme.BTN_SECONDARY, 20))

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.app.goto("game")
            elif event.key == pygame.K_ESCAPE:
                self.app.goto("style")
        for button in self.buttons:
            if button.handle_event(event):
                return

    def update(self):
        pass

    @staticmethod
    def patrol(seconds):
        # Where the cat is `seconds` after the start: (x offset, direction, bounce in pixels).
        t = seconds % sum(step[0] for step in PATROL)
        for duration, x0, x1, direction in PATROL:
            if t < duration:
                u = t / duration
                u = u * u * (3 - 2 * u)                       # gentle start and stop
                bounce = BOUNCE_PX * abs(math.sin(math.pi * STEPS_PER_SECOND * seconds)) if direction else 0
                return x0 + (x1 - x0) * u, direction, round(bounce)
            t -= duration
        return 0, 0, 0

    def draw(self, surface):
        surface.fill(theme.BG)
        mouse = pygame.mouse.get_pos()
        cx = theme.WIDTH // 2
        if theme.is_jack():
            offset, direction, bounce = self.patrol(pygame.time.get_ticks() / 1000)
            theme.draw_piece(surface, (cx + offset, 118), 128, (direction, 0) if direction else None,
                             None, None if direction else "front", bounce)
        else:
            theme.draw_piece(surface, (cx, 118), 128)
        theme.draw_text(surface, "Knight's Tour Game", 54, theme.TEXT, (cx, 186), bold=True,
                        anchor="midtop")
        theme.draw_text(surface, theme.STYLES[theme.STYLE], 20, theme.GOLD, (cx, 256), bold=True,
                        anchor="midtop")
        for button in self.buttons:
            button.draw(surface, mouse)
