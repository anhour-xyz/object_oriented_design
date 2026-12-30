from tic_tac_toe.symbol import Symbol

class Player:
    def __init__(self, player_id: int, symbol: Symbol):
        self.player_id = player_id
        self.symbol = symbol

    def get_player_id(self):
        return self.player_id

    def get_symbol(self):
        return self.symbol

    


    
