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

    def can_select(self, point, color): # daca am piese pe bara nu pot selecta piese de pe tabla
        if point == self.off_point(color):  # iesirea nu e o piesa
            return False
        if point == self.bar_point(color):
            return self.bar[color] > 0
        return self.bar[color] == 0 and self.owner(point) == color

    def target_point(self, point, dice, color): # doar calc pozitia unde se duce
        target = point - dice * color # alb coboara (24 -> 1), negru urca (1 -> 24)
        if target < 1 or target > 24:
            return self.off_point(color)
        return target

    def can_move(self, point, dice, color): #verific daca pot muta
        if point == self.bar_point(color): #vreau sa bag o piesa de pe tabla
            if self.bar[color] == 0: #daca nu am piese pe bara, nu pot
                return False
        else:
            if self.bar[color] > 0: #daca am piesa pe bara, sunt obligat sa o mut
                return False
            if self.owner(point) != color:
                return False

        target = self.target_point(point, dice, color)
        if target == self.off_point(color):
            return self.can_remove(point, dice, color)
        if self.points[target] * color <= -2:
            return False
        return True

    def move(self, point, dice, color): #mut
        target = self.target_point(point, dice, color)

        if point == self.bar_point(color):  # piesa pleaca de pe bara?
            self.bar[color] -= 1
        else:
            self.points[point] -= color

        if target == self.off_point(color):  # piesa iese de pe tabla
            self.off[color] += 1
            return

        if self.points[target] * color == -1: # daca e fix o piesa de a adversarului,
            self.points[target] = 0 #o scot
            self.bar[-color] += 1
            #o pun pe bara

        self.points[target] += color #pun piesa mea

    def has_any_move(self,color, dice_values): # verific daca mai poate face vreo miscare cu zarurile date
        surse = [self.bar_point(color)] + list(range(1,25)) # la alb se pune 25 bara, la negru 0 bara + toate pozitiile
        for point in surse:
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

    def bar_point(self, color): # bara e o pozitie in afara tablei, 25 alb, 0 negru
        return 25 if color == self.white else 0

    #--------------------------------------- cand pot scoate piese

    def home_points(self, color): # spune in functie de culoare care sunt coloanele casei
        return range(1,7) if color == self.white else range(19,25)

    def off_point(self, color):
        return 0 if color == self.white else 25

    def all_in_home(self, color):
        if self.bar[color] > 0:
            return False
        for point in range(1, 25):
            if self.owner(point) == color and point not in self.home_points(color):
                return False
        return True

    def can_remove(self, point, dice, color): # pot scoate piesa asta?
        if not self.all_in_home(color):
            return False
        dist = abs(point - self.off_point(color)) # cat mai am pana la iesire

        if dice == dist:
            return True
        for p in self.home_points(color): # zar mai mare, doar cea mai departata piesa
            if self.owner(p) == color and abs(p - self.off_point(color)) > dist:
                return False
        return True


    def has_won(self, color):
        return self.off[color] == 15