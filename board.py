class Board:
    def __init__(self):
        self.board = [0] * 36

    def get_cell(self, row, col):
        return self.board[6 * row + col]

    def set_cell(self, row, col, symbol):
        self.board[6 * row + col] = symbol
    
    def get_row(self, row_index):
        return self.board[row_index * 6: row_index * 6 + 6]

        