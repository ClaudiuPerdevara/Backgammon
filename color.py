from enum import Enum

class Color(Enum):
    white = 1
    black = -1

    def opponent(self):
        return Color(-self.value)

    def direction(self):
        pass

    def