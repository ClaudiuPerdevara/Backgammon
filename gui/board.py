import os
import pygame
from gui.checker import Checker

class Board:

    ZARURI = {
        1: [(0.5, 0.5)],
        2: [(0.25, 0.25), (0.75, 0.75)],
        3: [(0.25, 0.25), (0.5, 0.5), (0.75, 0.75)],
        4: [(0.25, 0.25), (0.75, 0.25), (0.75, 0.75), (0.25, 0.75)],
        5: [(0.25, 0.25), (0.75, 0.25), (0.75, 0.75), (0.25, 0.75), (0.5, 0.5)],
        6: [(0.25, 0.25), (0.75, 0.25), (0.25, 0.5), (0.75, 0.5), (0.25, 0.75), (0.75, 0.75)],
    }

    dice_size = 56
    dice_gap = 16
    dice_corner_radius = 10
    dice_color = (240, 238, 232)
    dice_pip_color = (30, 32, 36)

    background_color = (38, 42, 48)
    dot_color = (48, 53, 60)
    triangle_color_white = (255, 255, 255, 40)
    triangle_color_black = (0, 0, 0, 80)
    bar_color = (255, 255, 255, 24)
    number_color = (225, 228, 232, 180)
    checker_white_color = (244, 238, 224)
    checker_white_edge = (192, 184, 166)
    checker_black_color = (232, 98, 82)
    checker_black_edge = (168, 62, 52)

    # netezire margini
    smooth_scale = 4

    # punctulete
    dot_spacing = 14
    dot_radius = 1

    # zona de joc
    play_area_height = 800
    checker_radius = 32

    # triunghiuri
    tr_width = 110
    tr_gap = 4
    tr_height = 360

    # bara
    bar_width = 64
    bar_margin = 12
    bar_corner_radius = 10

    # numere
    number_font_path = os.path.join('assets', 'fonts', 'Poppins-SemiBold.ttf')
    number_font_size = 20
    number_offset = 22

    def __init__(self, screen_size):
        screen_width, screen_height = screen_size

        tr_per_row = 12
        self.play_area_width = (tr_per_row * self.tr_width + self.bar_width + 2 * self.bar_margin)

        self.play_area_left = (screen_width - self.play_area_width) // 2 # centrez pe orizontala
        self.play_area_top = (screen_height - self.play_area_height) // 2 # centrez pe verticala
        self.play_area_right = self.play_area_left + self.play_area_width # aflu unde e marginea din dreapta
        self.play_area_bottom = self.play_area_top + self.play_area_height # aflu unde e marginea de jos
        self.bar_left = (self.play_area_left + 6 * self.tr_width + self.bar_margin) # aflu unde e marginea din stanga a barei din mijloc

        self.number_font = self.load_font()

        self.background = pygame.Surface(screen_size)
        self.draw_background(self.background)

        self.white_down = self.make_triangle(self.triangle_color_white, True)
        self.white_up = self.make_triangle(self.triangle_color_white, False)
        self.black_down = self.make_triangle(self.triangle_color_black, True)
        self.black_up = self.make_triangle(self.triangle_color_black, False)
        self.bar_image = self.make_bar()

        self.white_checker = Checker(self.checker_radius, self.checker_white_color, self.checker_white_edge)
        self.black_checker = Checker(self.checker_radius, self.checker_black_color, self.checker_black_edge)

        self.dice_images = {}
        for value in range(1,7):
            self.dice_images[value] = self.make_dice(value)

    def load_font(self):
        if os.path.exists(self.number_font_path):
            return pygame.font.Font(self.number_font_path, self.number_font_size)
        return pygame.font.SysFont('segoeui', self.number_font_size, bold=True)

    def is_top(self, point):
        return point >= 13

    def point_column(self, point):
        if self.is_top(point):
            return point - 13
        return 12 - point

    def point_slot_left(self, point): # iau coordonata x de unde incepe triunghiul
        column = self.point_column(point)
        slot_left = self.play_area_left + column * self.tr_width
        if column >= 6:
            slot_left = slot_left + self.bar_width + 2 * self.bar_margin
        return slot_left

    def point_center_x(self, point): # iau coordonata din mijloc a triunghiului
        return self.point_slot_left(point) + self.tr_width // 2

    def triangle_corners(self, point):
        slot_left = self.point_slot_left(point)
        half_gap = self.tr_gap // 2
        base_left = slot_left + half_gap
        base_right = slot_left + self.tr_width - half_gap
        varf_x = self.point_center_x(point)

        if self.is_top(point):
            base_y = self.play_area_top
            varf_y = self.play_area_top + self.tr_height
        else:
            base_y = self.play_area_bottom
            varf_y = self.play_area_bottom - self.tr_height

        return [(base_left, base_y), (base_right, base_y), (varf_x, varf_y)]

    # desenare

    def draw(self, screen):
        screen.blit(self.background, (0, 0))
        self.draw_triangles(screen)
        self.draw_bar(screen)
        self.draw_numbers(screen)

    def draw_background(self, surface):
        surface.fill(self.background_color)
        for x in range(0, surface.get_width(), self.dot_spacing):
            for y in range(0, surface.get_height(), self.dot_spacing):
                pygame.draw.circle(surface, self.dot_color, (x, y), self.dot_radius)

    def make_triangle(self, color, pointing_down):
        s = self.smooth_scale
        width = self.tr_width - self.tr_gap
        height = self.tr_height

        big = pygame.Surface((width * s, height * s), pygame.SRCALPHA)
        big.fill((color[0], color[1], color[2], 0))
        if pointing_down:
            corners = [(0, 0), (width * s, 0), (width * s // 2, height * s)]
        else:
            corners = [(0, height * s), (width * s, height * s), (width * s // 2, 0)]
        pygame.draw.polygon(big, color, corners)

        return pygame.transform.smoothscale(big, (width, height))

    def make_bar(self):
        s = self.smooth_scale
        big = pygame.Surface((self.bar_width * s, self.play_area_height * s), pygame.SRCALPHA)
        big.fill((self.bar_color[0], self.bar_color[1], self.bar_color[2], 0))
        pygame.draw.rect(big, self.bar_color, big.get_rect(), border_radius=self.bar_corner_radius * s)

        return pygame.transform.smoothscale(big, (self.bar_width, self.play_area_height))

    def draw_triangles(self, screen):
        for point in range(1, 25):
            x = self.point_slot_left(point) + self.tr_gap // 2
            if self.is_top(point):
                y = self.play_area_top
                image = self.white_down if point % 2 == 0 else self.black_down
            else:
                y = self.play_area_bottom - self.tr_height
                image = self.white_up if point % 2 == 0 else self.black_up
            screen.blit(image, (x, y))

    def draw_bar(self, screen):
        screen.blit(self.bar_image, (self.bar_left, self.play_area_top))

    def draw_numbers(self, screen):
        for point in range(1, 25):
            numar = self.number_font.render(str(point), True, self.number_color[:3])
            numar.set_alpha(self.number_color[3])
            if self.is_top(point):
                y = self.play_area_top - self.number_offset
            else:
                y = self.play_area_bottom + self.number_offset

            numar_rect = numar.get_rect(center=(self.point_center_x(point), y))
            screen.blit(numar, numar_rect)

    def checker_center(self, point, index):
        x = self.point_center_x(point)
        diameter = 2 * self.checker_radius + 1

        if self.is_top(point):
            y = self.play_area_top + self.checker_radius + index * diameter
        else:
            y = self.play_area_bottom - self.checker_radius - index * diameter
        return x, y

    def draw_checker(self, screen, state):
        for point in range(1, 25):
            owner = state.owner(point)
            if owner is None:
                continue
            if owner == state.white:
                piece = self.white_checker.surface
            else:
                piece = self.black_checker.surface

            for idx in range(state.count(point)):
                x, y = self.checker_center(point, idx)
                screen.blit(piece, (x - self.checker_radius, y - self.checker_radius))


    def make_dice(self, value):
        s = self.smooth_scale
        size = self.dice_size * s

        big = pygame.Surface((size, size), pygame.SRCALPHA)
        big.fill((self.dice_color[0], self.dice_color[1], self.dice_color[2], 0))
        pygame.draw.rect(big, self.dice_color, big.get_rect(), border_radius=self.dice_corner_radius * s)

        pip_radius = round(size * 0.09)

        for fx, fy in self.ZARURI[value]:
            pygame.draw.circle(big, self.dice_pip_color, (round(fx * size), round(fy * size)), pip_radius)

        return pygame.transform.smoothscale(big, (self.dice_size, self.dice_size))

    def draw_dice(self,screen, dice):
        if len(dice.zaruri) == 0:
            return

        bar_right = self.bar_left + self.bar_width
        center_x = (bar_right + self.play_area_right) // 2
        center_y = (self.play_area_top + self.play_area_bottom) // 2

        total_width = 2 * self.dice_size + self.dice_gap
        x = center_x - total_width // 2
        y = center_y - self.dice_size // 2

        for value in dice.zaruri:
            screen.blit(self.dice_images[value], (x, y))
            x += self.dice_size + self.dice_gap
