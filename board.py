class Board:
    def __init__(self):
        self.grid = [[[],[],[]],[[],[],[]],[[],[],[]]]
        self.player = ''
        self.gameWon = False

    def move(self, x, y):
        return False

    def checkForWin(self):
        return False

    def check_for_draw(self):
        return False

    def __str__(self):
        return ""