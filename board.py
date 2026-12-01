class Board:
    def __init__(self):
        self.grid = [[' ',' ',' '],[' ',' ',' '],[' ',' ',' ']]
        self.player = 'X'
        self.gameWon = False

    def move(self, x, y):
        if x not in [0, 1, 2]:
            raise ValueError
        if y not in [0,1,2]:
            raise ValueError

        else:
            if self.player == "X":
                self.grid[x][y] = self.player
                if not self.checkForWin():
                    self.player = "O"
            elif self.player == "O":
                self.grid[x][y] = self.player
                if not self.checkForWin():
                    self.player = "X"
            return True

    def checkForWin(self):
        if self.grid[0][0] == "X" and self.grid[1][0] == "X" and self.grid[2][0] == "X":
            self.gameWon = True
            return True
        if self.grid[0][0] == "X" and self.grid[0][1] == "X" and self.grid[0][2] == "X":
            self.gameWon = True
            return True
        if self.grid[0][0] == "X" and self.grid[1][1] == "X" and self.grid[2][2] == "X":
            self.gameWon = True
            return True
        if self.grid[0][1] == "O" and self.grid[1][1] == "O" and self.grid[2][1] == "O":
            self.gameWon = True
            return True
                 
    def check_for_draw(self):
        return True
    
    def __str__(self):
        string = str(self.grid[0][0]) + "|" + str(self.grid[1][0]) + "|" + str(self.grid[2][0]) + "\n"
        string2 = str("-+-+-") + "\n"
        string3 = str(self.grid[0][1]) + "|" + str(self.grid[1][1]) + "|" + str(self.grid[2][1]) + "\n"
        string4 = str("-+-+-") + "\n"
        string5 = str(self.grid[0][2]) + "|" + str(self.grid[1][2]) + "|" + str(self.grid[2][2]) + "\n"
        result = string + string2 + string3 + string4 + string5
        return result

board = Board()
print(board)