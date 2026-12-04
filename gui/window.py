import pygame
from gui.board import Board
from BoardState import BoardState
from Dice import Dice

class Window:
    width = 1920
    height = 1040
    fps = 60

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Table")
        self.clock = pygame.time.Clock()
        self.running = True
        self.board = Board(self.screen.get_size())
        self.state = BoardState()
        self.dice = Dice()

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
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if not self.dice.has_moves():
                    self.dice.roll()

    def draw(self):
        self.screen.fill((57, 62, 70))
        self.board.draw(self.screen)
        self.board.draw_checker(self.screen, self.state)
        self.board.draw_dice(self.screen, self.dice)
        pygame.display.flip()

