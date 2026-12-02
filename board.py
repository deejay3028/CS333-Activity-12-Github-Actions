class Board:
    def __init__(self):
        self.grid = [[' ',' ',' '],[' ',' ',' '],[' ',' ',' ']]
        self.player = "X"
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
        for i in range(3):
            # Check rows
            if self.grid[i][0] != ' ' and self.grid[i][0] == self.grid[i][1] == self.grid[i][2]:
                self.gameWon = True
                return True
            # Check columns
            if self.grid[0][i] != ' ' and self.grid[0][i] == self.grid[1][i] == self.grid[2][i]:
                self.gameWon = True
                return True

            # Check diagonals
            if self.grid[0][0] != ' ' and self.grid[0][0] == self.grid[1][1] == self.grid[2][2]:
                self.gameWon = True
                return True
            if self.grid[0][2] != ' ' and self.grid[0][2] == self.grid[1][1] == self.grid[2][0]:
                self.gameWon = True
                return True


        return False
                 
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