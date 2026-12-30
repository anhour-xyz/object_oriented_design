from tic_tac_toe.symbol import Symbol
class Board:
    def __init__(self, size: int):
        self.size = size
        self.grid = [[Symbol._ for _ in range(size)]for _ in range(size)]

    def is_valid_move(self,row:int,col:int):
        return ( 0 <= row < self.size and 0 <= col < self.size and self.grid[row][col] == Symbol._)

    def place_symbol(self,row:int,col:int,symbol:Symbol):
        if self.is_valid_move(row,col):
            self.grid[row][col] = symbol.value
        else:
            raise ValueError("Invalid placement")

    def is_full(self):
        return all(cell != Symbol._ for row in self.grid for cell in row)

    def display(self):
        return self.grid

    def check_win(self, row:int, col:int):
        symbol = self.grid[row][col]
        if symbol == Symbol._: return False
        if all(self.grid[row][i] == symbol for i in range(self.size)): return True

        if all(self.grid[i][col] == symbol for i in range(self.size)): return True

        if row == col:
            if all(self.grid[i][i] == symbol for i in range(self.size)): return True

        if row + col == self.size - 1:
            if all(self.grid[i][self.size-i-1] == symbol for i in range(self.size)): return True

        return False
                                     

        



    


        
