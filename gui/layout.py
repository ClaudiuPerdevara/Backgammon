from gui.theme import Theme


class Layout:
    def __init__(self, screen_size):
        screen_width, screen_height = screen_size
        self.screen_width = screen_width

        tr_per_row = 12
        self.play_area_width = (tr_per_row * Theme.tr_width + Theme.bar_width + 2 * Theme.bar_margin)

        self.play_area_left = (screen_width - self.play_area_width) // 2 # centrez pe orizontala
        self.play_area_top = (screen_height - Theme.play_area_height) // 2 # centrez pe verticala
        self.play_area_right = self.play_area_left + self.play_area_width
        self.play_area_bottom = self.play_area_top + Theme.play_area_height
        self.bar_left = self.play_area_left + 6 * Theme.tr_width + Theme.bar_margin
        self.bar_right = self.bar_left + Theme.bar_width
        self.middle_y = (self.play_area_top + self.play_area_bottom) // 2

    def is_top(self, point):
        return point >= 13

    def point_column(self, point):
        if self.is_top(point):
            return point - 13
        return 12 - point

    def point_slot_left(self, point): # iau coordonata x de unde incepe triunghiul
        column = self.point_column(point)
        slot_left = self.play_area_left + column * Theme.tr_width
        if column >= 6:
            slot_left = slot_left + Theme.bar_width + 2 * Theme.bar_margin
        return slot_left

    def point_center_x(self, point): # iau coordonata din mijloc a triunghiului
        return self.point_slot_left(point) + Theme.tr_width // 2

    def triangle_corners(self, point):
        slot_left = self.point_slot_left(point)
        half_gap = Theme.tr_gap // 2
        base_left = slot_left + half_gap
        base_right = slot_left + Theme.tr_width - half_gap
        varf_x = self.point_center_x(point)

        if self.is_top(point):
            base_y = self.play_area_top
            varf_y = self.play_area_top + Theme.tr_height
        else:
            base_y = self.play_area_bottom
            varf_y = self.play_area_bottom - Theme.tr_height

        return [(base_left, base_y), (base_right, base_y), (varf_x, varf_y)]

    def checker_center(self, point, index):
        index = min(index, Theme.max_stack - 1)
        x = self.point_center_x(point)
        diameter = 2 * Theme.checker_radius + 1

        if self.is_top(point):
            y = self.play_area_top + Theme.checker_radius + index * diameter
        else:
            y = self.play_area_bottom - Theme.checker_radius - index * diameter
        return x, y

    def dice_start(self): # coltul stanga-sus al primului zar
        center_x = (self.bar_right + self.play_area_right) // 2
        total_width = 2 * Theme.dice_size + Theme.dice_gap
        x = center_x - total_width // 2
        y = self.middle_y - Theme.dice_size // 2
        return x, y

    def point_at(self, x, y): # aflu pe ce pozitie s-a dat click
        for point in range(1, 25):
            left = self.point_slot_left(point)
            if left <= x < left + Theme.tr_width:
                if self.is_top(point) and self.play_area_top <= y < self.middle_y:
                    return point
                if not self.is_top(point) and self.middle_y <= y < self.play_area_bottom:
                    return point
        return None

    def is_on_bar(self, x, y): #am dat click pe bara?
        return self.bar_left <= x < self.bar_right and self.play_area_top <= y < self.play_area_bottom

    def bar_checker_center(self, color, index): # unde sta piesa pe bara
        index = min(index, Theme.max_stack - 1)
        x = (self.bar_left + self.bar_right) // 2
        diameter = 2 * Theme.checker_radius + 1
        offset = Theme.checker_radius + 10 + index * diameter
        return x, self.middle_y - offset * color # la alb scad offset, piesele urca , la negru adun ca sa coboare piesele

    def off_rect(self, color):
        x = self.play_area_right + 40
        if color == 1:
            y = self.play_area_bottom - Theme.tr_height
        else:
            y = self.play_area_top
        return x, y, 80, Theme.tr_height

    def is_on_off(self, x, y, color):
        left, top, width, height = self.off_rect(color)
        return left <= x < left + width and top <= y < top + height

    def button_rects(self): # unde sunt butoanele: stanga si dreapta zarurilor
        dice_x, _ = self.dice_start()
        dice_width = 2 * Theme.dice_size + Theme.dice_gap
        y = self.middle_y - Theme.button_height // 2
        return {
            "undo": (dice_x - 20 - Theme.button_width, y, Theme.button_width, Theme.button_height),
            "confirm": (dice_x + dice_width + 20, y, Theme.button_width, Theme.button_height),
            "save": (self.screen_width - 130, 20, Theme.icon_size, Theme.icon_size),
            "load": (self.screen_width - 70, 20, Theme.icon_size, Theme.icon_size),
        }

    def button_at(self, x, y): # pe ce buton am dat click
        for name, (left, top, width, height) in self.button_rects().items():
            if left <= x < left + width and top <= y < top + height:
                return name
        return None
