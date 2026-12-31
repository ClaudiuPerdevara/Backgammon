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

            count = state.count(point)
            for idx in range(min(count, Theme.max_stack)):  # cel mult 5
                x, y = self.layout.checker_center(point, idx)
                screen.blit(piece, (x - Theme.checker_radius, y - Theme.checker_radius))
            if count > Theme.max_stack:  # sunt mai multe -> scriu cate
                self.draw_count(screen, count, x, y)

    def draw_selection(self, screen, state, point, color):
        if point is None:
            return
        if point == state.bar_point(color):
            x, y = self.layout.bar_checker_center(color, state.bar[color] - 1)
        else:
            x, y = self.layout.checker_center(point, state.count(point) - 1)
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

    def draw_targets(self, screen, state, targets, color):
        for t in targets:
            if t < 1 or t > 24:
                continue
            if state.owner(t) == color:
                idx = state.count(t)
            else:
                idx = 0
            x, y = self.layout.checker_center(t, idx)
            screen.blit(self.images.target_marker, (x - Theme.checker_radius, y - Theme.checker_radius))

    def is_on_bar(self, x, y):
        return self.layout.is_on_bar(x, y)

    def draw_bar_checkers(self, screen, state):
        for color in (state.white, state.black):
            piece = self.images.white_checker if color == state.white else self.images.black_checker

            count = state.bar[color]
            for idx in range(min(count, Theme.max_stack)):
                x, y = self.layout.bar_checker_center(color, idx)
                screen.blit(piece, (x - Theme.checker_radius, y - Theme.checker_radius))
            if count > Theme.max_stack:  # sunt mai multe -> scriu cate
                self.draw_count(screen, count, x, y)


    def draw_message(self, screen, message):
        text = self.images.number_font.render(message, True, Theme.selection_color)
        center_x = (self.layout.play_area_left + self.layout.bar_left) // 2
        screen.blit(text, text.get_rect(center=(center_x, self.layout.middle_y)))


    def is_on_off(self, x, y, color):
        return self.layout.is_on_off(x, y, color)

    def draw_off(self, screen, state, targets, current):
        for color in (state.white, state.black):
            left, top, width, height = self.layout.off_rect(color)
            pygame.draw.rect(screen, Theme.dot_color, (left, top, width, height), border_radius = 8)

            piece_color = Theme.checker_white_color if color == state.white else Theme.checker_black_color
            slab = height // 15  # incap 15 piese
            for idx in range(state.off[color]):
                if color == state.white:
                    y = top + height - (idx + 1) * slab  # de jos in sus
                else:
                    y = top + idx * slab  # de sus in jos
                pygame.draw.rect(screen, piece_color, (left + 4, y + 2, width - 8, slab - 4), border_radius=4)

            if color == current and state.off_point(color) in targets:  # pot scoate
                pygame.draw.rect(screen, Theme.selection_color, (left, top, width, height), 3, border_radius=8)

    def draw_score(self, screen, score):
        text = self.images.number_font.render(f"White {score[1]} - {score[-1]} Black", True, Theme.number_color[:3])
        x = self.layout.play_area_right - text.get_width()
        screen.blit(text, (x, self.layout.play_area_top - 60))

    def draw_count(self, screen, count, x, y): # numarul de piese, scris pe piesa
        text = self.images.number_font.render(str(count), True, Theme.background_color)
        screen.blit(text, text.get_rect(center=(x, y)))

    def button_at(self, x, y):
        return self.layout.button_at(x, y)

    def draw_button(self, screen, name, text):
        rect = pygame.Rect(self.layout.button_rects()[name])
        pygame.draw.rect(screen, Theme.selection_color, rect, border_radius=10)
        image = self.images.number_font.render(text, True, Theme.background_color)
        screen.blit(image, image.get_rect(center=rect.center))

    def draw_dragged(self, screen, state, color): # piesa de la cursor
        piece = self.images.white_checker if color == state.white else self.images.black_checker
        x, y = pygame.mouse.get_pos()
        screen.blit(piece, (x - Theme.checker_radius, y - Theme.checker_radius))

    def draw_icons(self, screen):
        for name, icon in self.images.icons.items():
            left, top, _, _ = self.layout.button_rects()[name]
            screen.blit(icon, (left, top))

    def draw_notice(self, screen, text):
        image = self.images.number_font.render(text, True, Theme.selection_color)
        center_x = (self.layout.bar_left + self.layout.bar_right) // 2
        screen.blit(image, image.get_rect(center=(center_x, self.layout.play_area_top - 48)))