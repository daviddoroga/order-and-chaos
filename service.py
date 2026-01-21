from board import Board
class Service:

    def __init__(self,board):
        self.board = board

    def move(self, row, col, symbol):
        self.board.set_cell(row, col, symbol)
        
    def Order_won(self):
        for row in range(6):
            for col in range(6):
                if self.board.get_cell(row, col) != 0:
                    # Check horizontal (5 in a row)
                    if col + 4 < 6 and col + 4 >= 0 and self.board.get_cell(row, col + 1) == self.board.get_cell(row, col) and self.board.get_cell(row, col + 2) == self.board.get_cell(row, col) and self.board.get_cell(row, col + 3) == self.board.get_cell(row, col) and self.board.get_cell(row, col + 4) == self.board.get_cell(row, col):
                        return True
                    # Check vertical (5 in a row)
                    elif row + 4 < 6 and row + 4 >= 0 and self.board.get_cell(row + 1, col) == self.board.get_cell(row, col) and self.board.get_cell(row + 2, col) == self.board.get_cell(row, col) and self.board.get_cell(row + 3, col) == self.board.get_cell(row, col) and self.board.get_cell(row + 4, col) == self.board.get_cell(row, col):
                        return True
                    # Check diagonal down-right (5 in a row)
                    elif row + 4 < 6 and row + 4 >= 0 and col + 4 < 6 and col + 4 >= 0 and self.board.get_cell(row + 1, col + 1) == self.board.get_cell(row, col) and self.board.get_cell(row + 2, col + 2) == self.board.get_cell(row, col) and self.board.get_cell(row + 3, col + 3) == self.board.get_cell(row, col) and self.board.get_cell(row + 4, col + 4) == self.board.get_cell(row, col):
                        return True
                    # Check diagonal up-right (5 in a row)
                    elif row - 4 < 6 and row - 4 >= 0 and col + 4 < 6 and col + 4 >= 0 and self.board.get_cell(row - 1, col + 1) == self.board.get_cell(row, col) and self.board.get_cell(row - 2, col + 2) == self.board.get_cell(row, col) and self.board.get_cell(row - 3, col + 3) == self.board.get_cell(row, col) and self.board.get_cell(row - 4, col + 4) == self.board.get_cell(row, col):
                        return True
        return False

    def save_file(self):
        board_data_string = ""
        file_handle = open("file.txt", "w")
        for row in range(6):
            for col in range(6):
                board_data_string = board_data_string + str(self.board.get_cell(row, col)) + " "
        file_handle.write(board_data_string)        
        file_handle.close()

    def read_file(self):
        board_values = []
        try: 
            file_handle = open("file.txt", "r")
            file_content = file_handle.read()
            board_values = file_content.split()
            for i in range(len(board_values)):
                board_values[i] = int(board_values[i])
            self.board.board = board_values

            file_handle.close()
        except Exception as e:
            print(e)