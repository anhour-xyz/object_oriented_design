from abc import ABC, abstractmethod

class ElevatorState(ABC):

    @abstractmethod
    def move(self,elevator):
        pass

    @abstractmethod
    def get_direction(self):
        pass
        


