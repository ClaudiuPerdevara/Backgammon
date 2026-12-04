import pygame


class Checker:
    scale = 4

    def __init__(self, radius, color, edge_color):
        self.radius = radius
        self.color = color
        self.edge_color = edge_color
        self.surface = self.build()

    def build(self):
        s = self.scale
        r = self.radius * s
        shadow = 4 * s
        big = pygame.Surface((2 * r, 2 * r + shadow), pygame.SRCALPHA)
        center = (r, r)

        pygame.draw.circle(big, (0, 0, 0, 90), (r, r + shadow), r) # umbra
        pygame.draw.circle(big, self.edge_color, center, r) # marginea
        pygame.draw.circle(big, self.color, center, r - 3 * s) # corpul piesei
        pygame.draw.circle(big, self.edge_color, center, r // 2, 2 * s) # cercul mic

        small_size = (big.get_width() // s, big.get_height() // s)
        return pygame.transform.smoothscale(big, small_size)
