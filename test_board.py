from board import Board
import unittest

class TestBoard(unittest.TestCase):
    def setUp(self):
        self.my_board = Board()

    #(Requirement 1)- board is initialized with an empty 3x3 grid
    def test_board_initialize(self):
        for i in range (3):
            for j in range (3):
                self.assertEqual(self.my_board.grid[i][j], ' ')

    #Requirement 8- parameters should be between 0-2, move raises ValueError when index is out of boards
    def test_if_x_is_not_valid(self):
        with self.assertRaises(ValueError):
            self.my_board.move(4, 2)

    
    def test_if_y_is_not_valid(self):
         with self.assertRaises(ValueError):
             self.my_board.move(1, -5)

     #test that if the user inputs a string, it gets cast to an int which is out of bounds
    def test_input_validation(self):
        with self.assertRaises(ValueError):
            self.my_board.move('weeee', 2)

     #Requirement 3- move function returns true when valid, and properly marks the corresponding square
    def test_move_function(self):
        self.assertTrue(self.my_board.move(0, 0))
        self.assertEqual(self.my_board.grid[0][0], 'X')

     #(Requirement 2- X goes first, after move player attribute should equal 'O'
    def test_player_toggle(self):
        self.assertEqual(self.my_board.player, 'X')
        self.my_board.move(0, 0)
        self.assertEqual(self.my_board.player, 'O')

     #Requirement 4- Board should check for a win after every turn and checkWin function should return false at init
    def test_check_for_win_false_at_start(self):
        self.assertFalse(self.my_board.checkForWin())
    
    def test_check_for_win_row(self):
        self.my_board.move(0, 0) #X
        self.my_board.move(0, 1) #O
        self.my_board.move(1, 0) #X
        self.my_board.move(0, 2) #O
        self.my_board.move(2, 0) #X
        self.assertTrue(self.my_board.checkForWin())
        
    def test_check_for_win_row2(self):
        self.my_board.move(0, 1) #X
        self.my_board.move(0, 1) #O
        self.my_board.move(1, 1) #X
        self.my_board.move(0, 2) #O
        self.my_board.move(2, 1) #X
        self.assertTrue(self.my_board.checkForWin())
    
    def test_check_for_win_row3(self):
        self.my_board.move(0, 2) #X
        self.my_board.move(0, 1) #O
        self.my_board.move(1, 2) #X
        self.my_board.move(0, 2) #O
        self.my_board.move(2, 2) #X
        self.assertTrue(self.my_board.checkForWin())

    def test_check_for_win_column(self):
        self.my_board.move(0, 0) #X
        self.my_board.move(2, 0) #O
        self.my_board.move(0, 1)
        self.my_board.move(2, 1)
        self.my_board.move(0, 2)
        self.assertTrue(self.my_board.checkForWin())

    def test_check_for_win_diagonal(self):
        self.my_board.move(0, 0)
        self.my_board.move(1,2)
        self.my_board.move(1, 1)
        self.my_board.move(2,1)
        self.my_board.move(2, 2)
        self.assertTrue(self.my_board.checkForWin())

    def test_check_for_win_diagonal2(self):
        self.my_board.move(2, 0)
        self.my_board.move(1,2)
        self.my_board.move(1, 1)
        self.my_board.move(2,1)
        self.my_board.move(0, 2)
        self.assertTrue(self.my_board.checkForWin())  
    

    # Requirement 5- Board should check for a tie once all board squares are full and no win is found
    def test_check_for_draw(self):
        self.my_board.move(0,0)
        self.my_board.move(0,1)
        self.my_board.move(0,2)
        self.my_board.move(1,1)
        self.my_board.move(1,0)
        self.my_board.move(1,2)
        self.my_board.move(2,1)
        self.my_board.move(2,0)
        self.my_board.move(2,2)
        #Final board state with this sequence:
        #X O X 
        #X O O
        #O X X
        self.assertTrue(self.my_board.check_for_draw())

    # #Requirement 6- use internal player property to list who won the game
    def test_correct_player_wins_X(self):
        self.my_board.move(0, 0) #X
        self.my_board.move(0, 1) #O
        self.my_board.move(1, 0) #X
        self.my_board.move(0, 2) #O
        self.my_board.move(2, 0) #X
        self.assertTrue(self.my_board.checkForWin())
        self.assertTrue(self.my_board.gameWon)
        self.assertEqual(self.my_board.player, 'X')

    def test_correct_player_wins_O(self):
        self.my_board.move(0, 0) #X
        self.my_board.move(0, 1) #O
        self.my_board.move(1, 0) #X
        self.my_board.move(1, 1) #O
        self.my_board.move(0, 2) #X
        self.my_board.move(2, 1) #O
        self.assertTrue(self.my_board.checkForWin())
        self.assertTrue(self.my_board.gameWon)
        self.assertEqual(self.my_board.player, 'O')

     #Requirement 7, board should be properly displayed/cast to a string
    def test_correct_display(self):
        board_string = str(self.my_board)
        self.assertEqual(board_string, " | | " + "\n" + "-+-+-" + "\n" + " | | " + "\n" + "-+-+-" + "\n" + " | | " + "\n")


    def test_correct_display_after_move(self):
        self.my_board.move(1,1)
        board_string = str(self.my_board)
        self.assertEqual(board_string, " | | " + "\n" + "-+-+-" + "\n" + " |X| " + "\n" + "-+-+-" + "\n" + " | | " + "\n")

    # New Test: Check for win on middle column for X
    def test_check_win_middle_column_x(self):
        self.my_board.move(1,0)
        self.my_board.move(0,0)
        self.my_board.move(1,1)
        self.my_board.move(0,1)
        self.my_board.move(1,2)
        self.assertTrue(self.my_board.checkForWin())

    def test_check_win_right_column_x(self):
        self.my_board.move(2,0)
        self.my_board.move(0,0)
        self.my_board.move(2,1)
        self.my_board.move(0,1)
        self.my_board.move(2,2)
        self.assertTrue(self.my_board.checkForWin())

if __name__ == "__main__":  
    unittest.main()