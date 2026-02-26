class Point(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __iadd__(self, other):
        self.x += other.x
        self.y += other.y
        return self

    def __isub__(self, other):
        self.x -= other.x
        self.y -= other.y
        return self

    def __add__(self, other):
        newPointX = self.x + other.x
        newPointY = self.y + other.y
        return Point(newPointX, newPointY)

    def __sub__(self, other):
        newPointX = self.x - other.x
        newPointY = self.y - other.y
        return Point(newPOintX, newPointY)

    def __eq__(self, other):
        if type(self) == type(other):
            if self.x == other.x and self.y == other.y:
                return True
        else:
            return False

    def __ne__(self, other):
        if type(self) != type(other):
            return True
        elif self.x != other.x or self.y != other.y:
            return True
        else:
            return False

    def __str__(self):
        return str(self.x) + "," + str(self.y)

    __repr__ = __str__
