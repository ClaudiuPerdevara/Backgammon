import os

import pygame

from gui.checker import Checker
from gui.theme import Theme

ZARURI = {
    1: [(0.5, 0.5)],
    2: [(0.25, 0.25), (0.75, 0.75)],
    3: [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75)],
    4: [(0.25, 0.25), (0.75, 0.25), (0.75, 0.75), (0.25, 0.75)],
    5: [(0.25, 0.25), (0.75, 0.25), (0.75, 0.75), (0.25, 0.75), (0.5, 0.5)],
    6: [(0.25, 0.25), (0.75, 0.25), (0.25, 0.5), (0.75, 0.5), (0.25, 0.75), (0.75, 0.75)],
}


class Images:
    def __init__(self, screen_size):
        self.number_font = self.load_font()
        self.background = self.make_background(screen_size)

        self.white_down = self.make_triangle(Theme.triangle_color_white, True)
        self.white_up = self.make_triangle(Theme.triangle_color_white, False)
        self.black_down = self.make_triangle(Theme.triangle_color_black, True)
        self.black_up = self.make_triangle(Theme.triangle_color_black, False)
        self.bar = self.make_bar()

        self.white_checker = Checker(Theme.checker_radius, Theme.checker_white_color, Theme.checker_white_edge).surface
        self.black_checker = Checker(Theme.checker_radius, Theme.checker_black_color, Theme.checker_black_edge).surface

        self.dice = {}
        for value in range(1, 7):
            self.dice[value] = self.make_dice(value)

        self.target_marker = self.make_target_marker()
        self.switch_button = self.make_switch_button()

    def load_font(self):
        if os.path.exists(Theme.number_font_path):
            return pygame.font.Font(Theme.number_font_path, Theme.number_font_size)
        return pygame.font.SysFont('segoeui', Theme.number_font_size, bold=True)

    def make_background(self, size):
        surface = pygame.Surface(size)
        surface.fill(Theme.background_color)
        for x in range(0, surface.get_width(), Theme.dot_spacing):
            for y in range(0, surface.get_height(), Theme.dot_spacing):
                pygame.draw.circle(surface, Theme.dot_color, (x, y), Theme.dot_radius)
        return surface

    def make_triangle(self, color, pointing_down):
        s = Theme.smooth_scale
        width = Theme.tr_width - Theme.tr_gap
        height = Theme.tr_height

        big = pygame.Surface((width * s, height * s), pygame.SRCALPHA)
        big.fill((color[0], color[1], color[2], 0))
        if pointing_down:
            corners = [(0, 0), (width * s, 0), (width * s // 2, height * s)]
        else:
            corners = [(0, height * s), (width * s, height * s), (width * s // 2, 0)]
        pygame.draw.polygon(big, color, corners)

        return pygame.transform.smoothscale(big, (width, height))

    def make_bar(self):
        s = Theme.smooth_scale
        big = pygame.Surface((Theme.bar_width * s, Theme.play_area_height * s), pygame.SRCALPHA)
        big.fill((Theme.bar_color[0], Theme.bar_color[1], Theme.bar_color[2], 0))
        pygame.draw.rect(big, Theme.bar_color, big.get_rect(), border_radius=Theme.bar_corner_radius * s)

        return pygame.transform.smoothscale(big, (Theme.bar_width, Theme.play_area_height))

    def make_dice(self, value):
        s = Theme.smooth_scale
        size = Theme.dice_size * s

        big = pygame.Surface((size, size), pygame.SRCALPHA)
        big.fill((Theme.dice_color[0], Theme.dice_color[1], Theme.dice_color[2], 0))
        pygame.draw.rect(big, Theme.dice_color, big.get_rect(), border_radius=Theme.dice_corner_radius * s)

        pip_radius = round(size * 0.09)
        for fx, fy in ZARURI[value]:
            pygame.draw.circle(big, Theme.dice_pip_color, (round(fx * size), round(fy * size)), pip_radius)

        return pygame.transform.smoothscale(big, (Theme.dice_size, Theme.dice_size))

    def make_target_marker(self):
        s = Theme.smooth_scale
        r = Theme.checker_radius * s
        c = Theme.target_color

        big = pygame.Surface((2 * r, 2 * r), pygame.SRCALPHA)
        big.fill((c[0], c[1], c[2], 0))
        pygame.draw.circle(big, c, (r,r), r)

        size = 2 * Theme.checker_radius
        return pygame.transform.smoothscale(big, (size, size))

    def make_switch_button(self):
        s = Theme.smooth_scale
        w = Theme.button_width
        h = Theme.button_height
        c = Theme.button_color

        big = pygame.Surface((w * s, h * s), pygame.SRCALPHA)
        big.fill((c[0], c[1], c[2], 0))
        pygame.draw.rect(big, c, big.get_rect(), border_radius=Theme.button_corner_radius * s)
        button = pygame.transform.smoothscale(big, (w, h))

        text = self.number_font.render("S", True, Theme.button_text_color)
        button.blit(text, text.get_rect(center=(w // 2, h // 2)))
        return button