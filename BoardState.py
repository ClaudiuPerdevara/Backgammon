class BoardState:

    white = 1
    black = -1

    start_pos_white = {24: 2, 13:5, 8: 3, 6: 5}
    #negrul are piesele in oglinda si se iau cu 25 - p

    def __init__(self):
        self.points = [0] * 25
        self.bar = {self.white: 0 , self.black: 0}
        self.off = {self.white: 0 , self.black: 0}
        self.set_start_pos()

    def set_start_pos(self):
        self.points = [0] * 25
        for point, count in self.start_pos_white.items():
            self.points[point] = count * self.white
            self.points[25 - point] = count * self.black

    def count(self, point):
        return abs(self.points[point])

    def owner(self, point):
        if self.points[point] > 0:
            return self.white
        elif self.points[point] < 0:
            return self.black
        return None

    def target_point(self, point, dice, color):
        return point - dice * color


    def target_point(self, point, dice, color): # doar calc pozitia unde se duce
        return point - dice * color # alb coboara (24 -> 1), negru urca (1 -> 24)

    def can_move(self, point, dice, color): #verific daca pot muta
        if self.owner(point) != color:
            return False
        target = self.target_point(point, dice, color)
        if target < 1 or target > 24:
            return False
        if self.points[target] * color <= -2: # adversarul are 2+ piese deci nu pot
            return False
        return True

    def move(self, point, dice, color): #mut
        target = self.target_point(point, dice, color)

        self.points[point] -= color #scot piesa pe care o mut de acolo

        if self.points[target] * color == -1: # daca e fix o piesa de a adversarului,
            self.points[target] = 0 #o scot
            self.bar[-color] += 1
            #o pun pe bara

        self.points[target] += color #pun piesa mea

    def has_any_move(self,color, dice_values): # verific daca mai poate face vreo miscare cu zarurile date
        for point in range(1,25):
            for d in dice_values:
                if self.can_move(point, d, color):
                    return True
        return False

    def possible_moves(self, point, color, dice_values):
        targets = []
        for d in dice_values:
            if self.can_move(point, d, color):
                t = self.target_point(point, d, color)
                if t not in targets:
                    targets.append(t)
        return targets