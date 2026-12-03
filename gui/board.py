import os

import pygame


class Board:
    #   culori (R, G, B, alpha)
    background_color = (76, 69, 65)
    dot_color = (66, 60, 56)
    triangle_color_white = (255, 255, 255, 40)
    triangle_color_black = (0, 0, 0, 80)
    bar_color = (255, 255, 255, 35)
    number_color = (255, 255, 255, 200)

    # punctulete
    dot_spacing = 14
    dot_radius = 1

    # zona de joc
    play_area_height = 800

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

        self.layer = pygame.Surface(screen_size, pygame.SRCALPHA)
        self.draw_triangles(self.layer)
        self.draw_bar(self.layer)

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
        screen.blit(self.layer, (0, 0))
        self.draw_numbers(screen)

    def draw_background(self, surface):
        surface.fill(self.background_color)
        for x in range(0, surface.get_width(), self.dot_spacing):
            for y in range(0, surface.get_height(), self.dot_spacing):
                pygame.draw.circle(surface, self.dot_color, (x, y), self.dot_radius)

    def draw_triangles(self, surface):
        for point in range(1, 25):
            if point % 2 == 0:
                color = self.triangle_color_white
            else:
                color = self.triangle_color_black
            corners = self.triangle_corners(point)

            pygame.draw.polygon(surface, color, corners)

    def draw_bar(self, surface):
        pygame.draw.rect(surface, self.bar_color, (self.bar_left, self.play_area_top, self.bar_width, self.play_area_height), border_radius=self.bar_corner_radius)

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