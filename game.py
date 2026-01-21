from board import Board
from service import Service
from texttable import Texttable
from validation import Validation
import exceptions as ex
from ai import Ai

class Game:

    def __init__(self):
        self.board = Board()
        self.service = Service(self.board)

    def dictionary(self):
        return {0:' ',-1:'o',1:'x'}

    def dictionary_inverted(self):
        return {' ':0,'o':-1,'x':1}

    def __str__(self):
        symbol_map = self.dictionary()
        table = Texttable()
        for row_index in range(6):
            row = self.board.get_row(row_index)
            for col_index in range(6):
                display_char = symbol_map[row[col_index]]
                row[col_index] = display_char
            table.add_row(row)
        return table.draw()

    #===================================== print the table and form the dict to implement  the X AND O and

    def input(self):
        symbol_map_inverted = self.dictionary_inverted()
        row = int(input("number for the row: "))
        col = int(input("number for the column: "))
        symbol = input("Chose between x and o to put: ")
        save_choice = int(input("Write 1 if you wnat to save or 0 if you don't: "))
        if save_choice == 1:
            self.service.save_file()
        elif save_choice != 0:
            print("Wrong number!")
            
        Validation().validation_input(row, col, symbol, self.board)
        self.service.move(row, col, symbol_map_inverted[symbol])  # Convert symbol to numeric value (1 for x, -1 for o, 0 for empty)
    
 
def start():
    game = Game()
    try:
        load_choice = int(input("Write 1 to reload or 0 to have a new game:"))
        if load_choice == 1:
            game.service.read_file()
        elif load_choice != 0:
            print("Wrong number!")
    except Exception as e:
        print(e)
   
    print(game)
    ai_player = Ai(game.board, game.service)
    while True:
        try:
            game.input()
            if game.service.Order_won() == True:
                raise ex.HumanWon("Order has Won!!!")
                
            ai_player.random_move()
            if game.service.Order_won() == True:
                raise ex.HumanWon("Order has Won!!!")
               
            print(game)
            ai_player.free_moves()
        except ex.HumanWon as e:
            print(e)
            break
        except Exception as e:
            print(e)



start()    
