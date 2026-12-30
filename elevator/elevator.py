from elevator.direction import Direction

class Elevator:
    def __init__(self, elevator_id: int):
        self.elevator_id = elevator_id
        self.level = 1
        