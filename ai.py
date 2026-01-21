from board import Board
import random
import exceptions as ex 
class Ai:
    def __init__(self,board,service):
        self.board=board
        self.service=service
    
    def free_moves(self):
        available_moves = []
        for row in range(6):
            for col in range(6):
                if self.board.get_cell(row, col) == 0:
                    available_moves.append([row, col])
        print(len(available_moves))
        return available_moves

    def random_move(self):
        # First try to block Order from winning
        if self.win_move() == True:
            return
        available_moves = self.free_moves()
        num_available_moves = len(available_moves)
        if num_available_moves != 0:
            move_index = random.randint(0, num_available_moves - 1)
            # Extract row and column from the selected move
            cell_position = available_moves[move_index]
            row = cell_position[0]
            col = cell_position[1]
            # Randomly choose symbol (x=1 or o=-1)
            symbols = [1, -1]
            symbol_index = random.randint(0, 1)
            symbol = symbols[symbol_index]
            self.board.set_cell(row, col, symbol)
            available_moves = self.free_moves()
            if len(available_moves) == 0:
                raise ex.ComputerWon("Chaos has Won!!!")
    
    def win_move(self):
        for row in range(6):
            for col in range(6):
                if self.board.get_cell(row, col) == 0:
                    # Try placing 'x' (1) to block
                    self.board.set_cell(row, col, 1)
                    if self.service.Order_won() == True:
                        self.board.set_cell(row, col, -1)  # Block with 'o' instead
                        return True
                    # Try placing 'o' (-1) to block
                    self.board.set_cell(row, col, -1)
                    if self.service.Order_won() == True:
                        self.board.set_cell(row, col, 1)  # Block with 'x' instead
                        return True
                    # Reset to empty if neither blocks
                    self.board.set_cell(row, col, 0)
        return False
            



    
