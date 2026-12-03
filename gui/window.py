import pygame
from gui.board import Board

class Window:
    width = 1920
    height = 1120
    fps = 60

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Table")
        self.clock = pygame.time.Clock()
        self.running = True
        self.board = Board(self.screen.get_size())

    def run(self):
        while self.running:
            self.handle_events()
            self.draw()
            self.clock.tick(self.fps)
        pygame.quit()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def draw(self):
        self.screen.fill((57, 62, 70))
        self.board.draw(self.screen)
        pygame.display.flip()

