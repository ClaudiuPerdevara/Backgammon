import pygame


class Board:
    #   culori (R, G, B, alpha)
    background_color = (25, 55, 109)
    triangle_color_white = (255, 255, 255, 50)
    triangle_color_black = (0, 0, 0, 90)
    bar_color = (255, 255, 255, 35)
    number_color = (255, 255, 255, 180)

    # zona de joc
    play_area_left = 80
    play_area_top = 80
    play_area_height = 750

    # triunghiuri
    tr_width = 100
    tr_gap = 6
    tr_height = 320

    # bara
    bar_width = 60
    bar_margin = 10
    bar_corner_radius = 8

    # numere
    number_font_size = 16

    def __init__(self):
        tr_per_row = 12
        self.play_area_width = (tr_per_row * self.tr_width + self.bar_width + 2 * self.bar_margin)
        self.play_area_right = self.play_area_left + self.play_area_width # aflu unde e marginea din dreapta
        self.play_area_bottom = self.play_area_top + self.play_area_height # aflu unde e marginea de jos
        self.bar_left = (self.play_area_left + 6 * self.tr_width + self.bar_margin) # aflu unde e marginea din stanga a barei din mijloc

        self.number_font = pygame.font.SysFont('Arial', self.number_font_size, bold=True)

        self.layer = pygame.Surface((self.play_area_right, self.play_area_bottom), pygame.SRCALPHA)
        self.draw_triangles(self.layer)
        self.draw_bar(self.layer)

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
        screen.blit(self.layer, (0, 0))
        self.draw_numbers(screen)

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
                y = self.play_area_top - 16
            else:
                y = self.play_area_bottom + 16

            numar_rect = numar.get_rect(center=(self.point_center_x(point), y))
            screen.blit(numar, numar_rect)