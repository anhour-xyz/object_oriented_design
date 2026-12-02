from parking_lots.Parking_Spot import ParkingSpot
from parking_lots.Vehicle import Vehicle

class ParkingFloor:
    def __init__(self,floor_number:int, spots: list[ParkingSpot]):
        self.floor_number = floor_number
        self.spots = spots

    def find_available_spot(self,vehicle:Vehicle):
        for spot in self.spots:
            if spot.can_fit_vehicle(vehicle):
                return spot
        return None

    