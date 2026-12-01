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
        for (let i = 0; i < 3; i++) {
        // Row check
            if (
            board[i][0] !== ' ' &&
            board[i][0] === board[i][1] &&
            board[i][1] === board[i][2]
            ) {
            return board[i][0];
            }

            // Column check
            if (
            board[0][i] !== ' ' &&
            board[0][i] === board[1][i] &&
            board[1][i] === board[2][i]
            ) {
            return board[0][i];
            }
        }

        // Check top-left to bottom-right diagonal
        if (
            board[0][0] !== ' ' &&
            board[0][0] === board[1][1] &&
            board[1][1] === board[2][2]
        ) {
            return board[0][0];
        }

        // Check top-right to bottom-left diagonal
        if (
            board[0][2] !== ' ' &&
            board[0][2] === board[1][1] &&
            board[1][1] === board[2][0]
        ) {
            return board[0][2];
        }

        return null; // No winner found
                 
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