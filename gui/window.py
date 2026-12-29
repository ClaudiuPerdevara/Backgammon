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
        self.skip_until = None

    def run(self):
        while self.running:
            self.handle_events()
            self.update()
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
        self.board.draw_bar_checkers(self.screen, self.state)
        self.board.draw_targets(self.screen, self.state, targets, self.current)
        self.board.draw_selection(self.screen, self.state, self.selected, self.current)
        self.board.draw_dice(self.screen, self.dice)
        self.board.draw_turn(self.screen, self.current)
        self.board.draw_off(self.screen, self.state, targets, self.current)

        if self.skip_until is not None:
            self.board.draw_message(self.screen, "No valid moves")
        pygame.display.flip()

    def handle_click(self, x, y):
        if not self.dice.has_moves() or self.skip_until is not None:
            return

        if self.board.is_on_bar(x, y):  # click pe bara
            point = self.state.bar_point(self.current)
        elif self.board.is_on_off(x, y, self.current):  # click pe iesire
            point = self.state.off_point(self.current)
        else:  # click pe tabla
            point = self.board.point_at(x, y)

        if point is None:
            self.selected = None
            return

        if self.selected is not None:
            for d in sorted(self.dice.mutari_ramase):  # incerc zarurile, de la mic la mare
                if (self.state.can_move(self.selected, d, self.current)
                        and self.state.target_point(self.selected, d, self.current) == point):
                    self.state.move(self.selected, d, self.current)
                    self.dice.use(d)
                    self.selected = None
                    self.check_and_turn()
                    return

        if self.state.can_select(point, self.current):
            self.selected = point
        else:
            self.selected = None

    def check_and_turn(self):
        if self.state.has_any_move(self.current, self.dice.mutari_ramase):
            return
        self.selected = None
        if self.dice.has_moves():  # mai am zaruri, dar sunt blocat
            self.skip_until = pygame.time.get_ticks() + 2000
        else:  # am folosit toate zarurile
            self.end_turn()

    def end_turn(self):
        self.dice.reset()
        self.current = -self.current
        self.skip_until = None

    def update(self):  # a trecut pauza de skip?
        if self.skip_until is not None and pygame.time.get_ticks() >= self.skip_until:
            self.end_turn()