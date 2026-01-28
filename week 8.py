class Square:
    def __init__(self, side):
        self.side = side
        print("Square constructor called")

    def getPeri(self):
        return 4 * self.side

    def getArea(self):
        return self.side ** 2

    def __del__(self):
        print("Square destructor called")


class Cube(Square):
    def __init__(self, side):
        super().__init__(side)
        print("Cube constructor called")

    def getArea(self):
        return 6 * (self.side ** 2)

    def getVolume(self):
        return self.side ** 3

    def __del__(self):
        print("Cube destructor called")


# -------- Main Program --------
if __name__ == "__main__":
    sq = Square(4)
    print("Square Perimeter:", sq.getPeri())
    print("Square Area:", sq.getArea())

    print()

    cb = Cube(4)
    print("Cube Surface Area:", cb.getArea())
    print("Cube Volume:", cb.getVolume())
