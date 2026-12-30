from tic_tac_toe.board import Board
from tic_tac_toe.player import Player
from tic_tac_toe.symbol import Symbol
from tic_tac_toe.game import Game
def main():
    p1 = Player(1, Symbol.X)
    p2 = Player(2, Symbol.O)
    game = Game(p1,p2,3)
    while not game.is_over():
        print(game.board.display())
        player = game.current_player()
        print(f"Player {player.get_player_id()}'s turn")
        print(f"Symbol: {player.get_symbol().value}")
        try:
            row = int(input("Enter row: "))
            col = int(input("Enter column: "))
            game.make_move(row,col)
        except ValueError as e:
            print(e)
    print(game.board.display())
    print(f"Game over: {game.status.value}")

if __name__ == "__main__":
    main()
