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