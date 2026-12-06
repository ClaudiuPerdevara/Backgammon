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
        self.current = BoardState.white # a cui e randul
        self.selected = None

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

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                self.handle_click(event.pos[0], event.pos[1])

            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if not self.dice.has_moves():
                    self.dice.roll()
                    self.check_and_turn()

    def draw(self):
        targets = []
        if self.selected is not None:
            targets = self.state.possible_moves(self.selected, self.current, self.dice.mutari_ramase)

        self.board.draw(self.screen)
        self.board.draw_checker(self.screen, self.state)
        self.board.draw_targets(self.screen, self.state, targets, self.current)
        self.board.draw_selection(self.screen, self.state, self.selected)
        self.board.draw_dice(self.screen, self.dice)
        self.board.draw_switch_button(self.screen, self.dice)
        self.board.draw_turn(self.screen, self.current)
        pygame.display.flip()

    def handle_click(self, x,y):
        if not self.dice.has_moves():
            return
        if self.board.is_on_switch(x, y):  # click pe switch
            self.dice.swap()
            return
        point = self.board.point_at(x, y)
        if point is None:
            self.selected = None
            return

        if self.selected is not None and point == self.selected:  # al doilea click pe aceeasi piesa -> mut cu primul zar
            d = self.dice.mutari_ramase[0]
            if self.state.can_move(point, d, self.current):
                self.state.move(point, d, self.current)
                self.dice.use(d)
                self.selected = None
                self.check_and_turn()
            return

        if self.selected is not None:
            d = (self.selected - point) * self.current
            if d in self.dice.mutari_ramase and self.state.can_move(self.selected, d, self.current):
                self.state.move(self.selected, d, self.current)
                self.dice.use(d)
                self.selected = None
                self.check_and_turn()
                return

        if self.state.owner(point) == self.current:
            self.selected = point
        else:
            self.selected = None

    def check_and_turn(self):
        if not self.state.has_any_move(self.current, self.dice.mutari_ramase):
            self.dice.reset()
            self.current = -self.current
            self.selected = None