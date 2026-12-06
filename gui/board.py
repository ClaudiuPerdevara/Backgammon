import pygame

from gui.images import Images
from gui.layout import Layout
from gui.theme import Theme


class Board:
    def __init__(self, screen_size):
        self.layout = Layout(screen_size)
        self.images = Images(screen_size)

    def point_at(self, x, y):
        return self.layout.point_at(x, y)

    def draw(self, screen):
        screen.blit(self.images.background, (0, 0))
        self.draw_triangles(screen)
        self.draw_bar(screen)
        self.draw_numbers(screen)

    def draw_triangles(self, screen):
        for point in range(1, 25):
            x = self.layout.point_slot_left(point) + Theme.tr_gap // 2
            if self.layout.is_top(point):
                y = self.layout.play_area_top
                image = self.images.white_down if point % 2 == 0 else self.images.black_down
            else:
                y = self.layout.play_area_bottom - Theme.tr_height
                image = self.images.white_up if point % 2 == 0 else self.images.black_up
            screen.blit(image, (x, y))

    def draw_bar(self, screen):
        screen.blit(self.images.bar, (self.layout.bar_left, self.layout.play_area_top))

    def draw_numbers(self, screen):
        for point in range(1, 25):
            numar = self.images.number_font.render(str(point), True, Theme.number_color[:3])
            numar.set_alpha(Theme.number_color[3])
            if self.layout.is_top(point):
                y = self.layout.play_area_top - Theme.number_offset
            else:
                y = self.layout.play_area_bottom + Theme.number_offset

            numar_rect = numar.get_rect(center=(self.layout.point_center_x(point), y))
            screen.blit(numar, numar_rect)

    def draw_checker(self, screen, state):
        for point in range(1, 25):
            owner = state.owner(point)
            if owner is None:
                continue
            if owner == state.white:
                piece = self.images.white_checker
            else:
                piece = self.images.black_checker

            for idx in range(state.count(point)):
                x, y = self.layout.checker_center(point, idx)
                screen.blit(piece, (x - Theme.checker_radius, y - Theme.checker_radius))

    def draw_selection(self, screen, state, point):
        if point is None:
            return
        top_index = state.count(point) - 1
        x, y = self.layout.checker_center(point, top_index)
        pygame.draw.circle(screen, Theme.selection_color, (x, y), Theme.checker_radius + 3, 3)

    def draw_dice(self, screen, dice):
        if len(dice.zaruri) == 0:
            return

        x, y = self.layout.dice_start()
        for value in dice.zaruri:
            screen.blit(self.images.dice[value], (x, y))
            x += Theme.dice_size + Theme.dice_gap

    def draw_turn(self, screen, current):
        name = "White" if current == 1 else "Black"
        text = self.images.number_font.render("Turn: " + name, True, Theme.number_color[:3])
        screen.blit(text, (self.layout.play_area_left, self.layout.play_area_top - 60))

    def is_on_switch(self, x, y):
        return self.layout.is_on_switch(x, y)

    def draw_targets(self, screen, state, targets, color):
        for t in targets:
            if state.owner(t) == color:
                idx = state.count(t)
            else:
                idx = 0
            x, y = self.layout.checker_center(t, idx)
            screen.blit(self.images.target_marker, (x - Theme.checker_radius, y - Theme.checker_radius))

    def draw_switch_button(self, screen, dice):
        if len(set(dice.mutari_ramase)) < 2: # apare doar daca am 2 zaruri diferite de folosit
            return
        screen.blit(self.images.switch_button, self.layout.switch_button_pos())