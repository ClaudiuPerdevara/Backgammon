import copy

import pygame
from gui.board import Board
from BoardState import BoardState
from Dice import Dice
from AIPlayer import AIPlayer
from GameStorage import GameStorage

class Window:
    width = 1920
    height = 1040
    fps = 60
    match_points = 3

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

        self.winner = None
        self.points = 0
        self.score = {1: 0, -1: 0}
        self.start_rolls = []  # sumele de la inceput: [pc, eu]
        self.first_roll = True
        self.history = []  # pozele din tura asta, pt undo
        self.turn_done = False  # astept confirm
        self.dragging = False  # tin o piesa cu mouse-ul
        self.legal = []  # mutarile permise acum

        self.ai = AIPlayer(BoardState.black)
        self.ai_next = 0
        self.match_over = False

        self.storage = GameStorage()
        self.notice = ""
        self.notice_time = 0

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

            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                self.handle_release(event.pos[0], event.pos[1])

            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                if self.winner is not None:
                    self.new_game()
                elif self.is_ai_turn():
                    pass
                elif self.turn_done:
                    self.end_turn()
                elif not self.dice.has_moves():
                    if self.first_roll:
                        self.start_game()
                    else:
                        self.dice.roll()
                        self.check_and_turn()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_s:
                self.save_game()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_l:
                self.load_game()

    def draw(self):
        targets = []
        for point, d in self.legal:
            if point == self.selected:
                targets.append(self.state.target_point(point, d, self.current))

        self.board.draw(self.screen)
        shown = self.state
        if self.dragging:  # desenez tabla fara piesa pe care o tin
            shown = copy.deepcopy(self.state)
            shown.remove_piece(self.selected, self.current)

        self.board.draw_checker(self.screen, shown)
        self.board.draw_bar_checkers(self.screen, shown)
        self.board.draw_targets(self.screen, shown, targets, self.current)
        if not self.dragging:
            self.board.draw_selection(self.screen, self.state, self.selected, self.current)
        self.board.draw_dice(self.screen, self.dice)
        if not self.first_roll:  # inca nu stiu cine incepe
            self.board.draw_turn(self.screen, self.current)
        self.board.draw_off(self.screen, self.state, targets, self.current)
        self.board.draw_score(self.screen, self.score)

        if self.winner is not None:
            name = "White" if self.winner == 1 else "Black"
            if self.match_over:
                message = f"{name} wins the match! (SPACE = new match)"
            else:
                message = f"{name} wins! +{self.points}  (SPACE = new game)"
            self.board.draw_message(self.screen, message)

        if self.skip_until is not None:
            self.board.draw_message(self.screen, "No valid moves")
        if self.first_roll and self.winner is None:
            self.board.draw_message(self.screen, self.start_message())

        if self.turn_done and self.dice.has_moves():  # blocat dupa o mutare
            self.board.draw_message(self.screen, "No valid moves")
        if self.history and not self.is_ai_turn():
            self.board.draw_button(self.screen, "undo", "Undo")
        if self.turn_done and not self.is_ai_turn():
            self.board.draw_button(self.screen, "confirm", "Confirm")

        if self.dragging:
            self.board.draw_dragged(self.screen, self.state, self.current)

        self.board.draw_icons(self.screen)
        if pygame.time.get_ticks() < self.notice_time:
            self.board.draw_notice(self.screen, self.notice)

        pygame.display.flip()

    def handle_click(self, x, y):
        button = self.board.button_at(x, y)
        if button == "save":
            self.save_game()
            return
        if button == "load":
            self.load_game()
            return

        if self.is_ai_turn():
            return

        if button == "undo" and self.history:
            self.undo()
            return
        if button == "confirm" and self.turn_done:
            self.end_turn()
            return

        if not self.dice.has_moves() or self.skip_until is not None or self.turn_done:
            return

        point = self.mouse_point(x, y)
        if point is None:
            self.selected = None
            return

        if self.selected is not None and self.try_move(point):
            return

        if self.state.can_select(point, self.current):
            self.selected = point
            self.dragging = True  # am apasat pe o piesa
        else:
            self.selected = None

    def handle_release(self, x, y):  # am dat drumul la mouse
        if not self.dragging:
            return
        self.dragging = False

        point = self.mouse_point(x, y)
        if point == self.selected:  # n-am tras-o nicaieri, ramane selectata
            return
        if point is None or not self.try_move(point):  # loc gresit, revine
            self.selected = None

    def mouse_point(self, x, y):  # pixeli -> pozitie
        if self.board.is_on_bar(x, y):
            return self.state.bar_point(self.current)
        if self.board.is_on_off(x, y, self.current):
            return self.state.off_point(self.current)
        return self.board.point_at(x, y)

    def try_move(self, point):  # True daca am mutat piesa selectata pe point
        for d in sorted(self.dice.mutari_ramase):  # incerc zarurile, de la mic la mare
            if ((self.selected, d) in self.legal
                    and self.state.target_point(self.selected, d, self.current) == point):
                self.history.append((copy.deepcopy(self.state), self.dice.mutari_ramase.copy()))
                self.state.move(self.selected, d, self.current)
                self.dice.use(d)
                self.selected = None

                if self.state.has_won(self.current):
                    self.finish_game()
                else:
                    self.check_and_turn()
                return True
        return False

    def check_and_turn(self):
        self.legal = self.state.legal_moves(self.current, self.dice.mutari_ramase)
        if self.legal:
            return
        self.selected = None
        if self.history:  # am mutat ceva -> astept confirm
            self.turn_done = True
        else:  # blocat din prima
            self.skip_until = pygame.time.get_ticks() + 2000

    def undo(self):
        self.state, self.dice.mutari_ramase = self.history.pop()
        self.legal = self.state.legal_moves(self.current, self.dice.mutari_ramase)
        self.selected = None
        self.turn_done = False

    def end_turn(self):
        self.dice.reset()
        self.current = -self.current
        self.skip_until = None
        self.history = []
        self.turn_done = False

    def update(self):
        now = pygame.time.get_ticks()
        if self.skip_until is not None: # pauza de "No valid moves"
            if now >= self.skip_until:
                self.end_turn()
        elif self.is_ai_turn() and now >= self.ai_next:
            self.ai_step()

    def is_ai_turn(self):
        return self.current == self.ai.color and not self.first_roll and self.winner is None

    def ai_step(self):  # un singur pas al pc-ului
        if self.turn_done:
            self.end_turn()
        elif not self.dice.has_moves():
            self.dice.roll()
            self.check_and_turn()
        else:
            point, d = self.ai.choose_move(self.legal)
            self.selected = point
            self.try_move(self.state.target_point(point, d, self.current))
        self.ai_next = pygame.time.get_ticks() + 700

    def finish_game(self):
        self.winner = self.current
        self.points = self.state.win_points(self.winner)
        self.score[self.winner] += self.points
        self.dice.reset()
        self.history = []
        self.match_over = self.score[self.winner] >= self.match_points

    def new_game(self):
        if self.match_over:
            self.score = {1: 0, -1: 0}
            self.match_over = False
        self.state = BoardState()  # tabla noua, scorul ramane
        self.winner = None
        self.first_roll = True

    def start_game(self):  # la fiecare space, pana stiu cine incepe
        if len(self.start_rolls) == 2:  # au dat amandoi
            pc, player = self.start_rolls
            self.start_rolls = []
            if pc != player:
                self.current = BoardState.white if player > pc else BoardState.black
                self.first_roll = False
                self.dice.roll()  # cine a castigat isi da zarurile
                self.check_and_turn()
                return

        self.dice.roll_start()
        self.start_rolls.append(sum(self.dice.zaruri))

    def start_message(self):
        if len(self.start_rolls) == 0:
            return "SPACE = PC rolls"
        if len(self.start_rolls) == 1:
            return f"PC rolled {self.start_rolls[0]}. SPACE = your roll"

        pc, player = self.start_rolls
        if pc == player:
            return f"PC {pc} - You {player}. Equal! SPACE = roll again"
        name = "You start" if player > pc else "PC starts"
        return f"PC {pc} - You {player}. {name}! SPACE = roll"

    # --------------------------------SAVE

    def show_notice(self, text):
        self.notice = text
        self.notice_time = pygame.time.get_ticks() + 1500

    def save_game(self):
        self.storage.save({
            "board": self.state.to_dict(),
            "dice": self.dice.zaruri,
            "moves_left": self.dice.mutari_ramase,
            "current": self.current,
            "score": [self.score[1], self.score[-1]],
            "first_roll": self.first_roll,
            "start_rolls": self.start_rolls,
            "turn_done": self.turn_done,
            "winner": self.winner,
            "points": self.points,
            "match_over": self.match_over,
        })
        self.show_notice("Game saved")

    def load_game(self):
        data = self.storage.load()
        if data is None:
            self.show_notice("No saved game")
            return

        self.state.from_dict(data["board"])
        self.dice.zaruri = data["dice"]
        self.dice.mutari_ramase = data["moves_left"]
        self.current = data["current"]
        self.score = {1: data["score"][0], -1: data["score"][1]}
        self.first_roll = data["first_roll"]
        self.start_rolls = data["start_rolls"]
        self.turn_done = data["turn_done"]
        self.winner = data["winner"]
        self.points = data["points"]
        self.match_over = data["match_over"]

        self.selected = None # nu se salveaza, o iau de la zero
        self.dragging = False
        self.history = []
        self.skip_until = None
        if self.dice.has_moves() and not self.turn_done:
            self.check_and_turn() # recalculez mutarile legale
        self.show_notice("Game loaded")
