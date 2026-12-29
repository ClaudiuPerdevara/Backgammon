import random

class Dice:
    def __init__(self):
        self.zaruri = []
        self.mutari_ramase = []

    def roll(self):
        self.zaruri = [random.randint(1,6),random.randint(1,6)]

        if(self.zaruri[0] == self.zaruri[1]):
            self.mutari_ramase = [self.zaruri[0]] * 4
        else:
            self.mutari_ramase = self.zaruri.copy()

    def use(self,value):
        self.mutari_ramase.remove(value)

    def has_moves(self):
        return len(self.mutari_ramase) > 0

    def reset(self):
        self.zaruri = []
        self.mutari_ramase = []

    def roll_start(self): # arunc doar ca sa vad cine incepe, nu am mutari
        self.roll()
        self.mutari_ramase = []

