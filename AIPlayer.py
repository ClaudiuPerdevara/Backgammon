import random

class AIPlayer():
    def __init__(self, color):
        self.color = color

    def choose_move(self, moves):
        return random.choice(moves)