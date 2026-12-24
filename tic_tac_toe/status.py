from enum import Enum

class Status(Enum):
    IN_PROGRESS = "in_progress"
    WINNER_X = "winner_x"
    WINNER_O = "winner_o"
    DRAW = "draw"