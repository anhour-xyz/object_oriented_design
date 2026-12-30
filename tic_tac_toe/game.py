from tic_tac_toe.board import Board
from tic_tac_toe.player import Player
from tic_tac_toe.status import Status
from tic_tac_toe.symbol import Symbol

class Game:
    def __init__(self, player1: Player, player2: Player, board_size:int):
        self.board = Board(board_size)
        self.players = [player1, player2]
        self.cur_idx = 0
        self.status = Status.IN_PROGRESS

    def current_player(self):
        return self.players[self.cur_idx]

    def switch_player(self):
        self.cur_idx = (self.cur_idx + 1) % len(self.players)

    def make_move(self, row: int, col: int):
        if self.status != Status.IN_PROGRESS:
            raise ValueError("Game is already over")
        player = self.current_player()
        symbol = player.get_symbol()
        self.board.place_symbol(row, col, symbol)

        if self.board.check_win(row,col):
            if symbol == Symbol.X:
                self.status = Status.WINNER_X
            else:
                self.status = Status.WINNER_O
        elif self.board.is_full():
            self.status = Status.DRAW
        else:
            self.switch_player()


    def is_over(self):
        return self.status != Status.IN_PROGRESS

    
    