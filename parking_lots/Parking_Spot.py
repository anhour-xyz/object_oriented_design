from parking_lots.Vehicle_Size import Vehicle_Size
from parking_lots.Vehicle import Vehicle

class ParkingSpot:
    def __init__(self, spot_id: str, spot_size: Vehicle_Size):
        self.spot_id = spot_id
        self.spot_size = spot_size
        self.is_occupied = False
        self.parked_vehicle = None

    def can_fit_vehicle(self, vehicle: Vehicle):
        if self.is_occupied: return False

        size_rank = {
            Vehicle_Size.SMALL: 1,
            Vehicle_Size.MEDIUM: 2,
            Vehicle_Size.LARGE: 3,
        }

        vehicle_rank = size_rank[vehicle.get_size()]
        spot_rank = size_rank[self.spot_size]
        return vehicle_rank <= spot_rank
        
    def get_spot_id(self):
        return self.spot_id

    def park_vehicle(self, vehicle: Vehicle):
        if not self.can_fit_vehicle(vehicle):
            raise ValueError(f"Vehicle cannot park in spot {self.spot_id}")
        self.parked_vehicle = vehicle
        self.is_occupied = True

    def unpark_vehicle(self):
        self.is_occupied = False

    def is_occupied_status(self):
        return self.is_occupied

    
