import uuid
from datetime import datetime, timezone
from parking_lots.Parking_Spot import ParkingSpot
from parking_lots.Vehicle import Vehicle

class Ticket:
    def __init__(self, vehicle: Vehicle, spot: ParkingSpot):
        self.ticket_id = str(uuid.uuid4())
        self.vehicle = vehicle
        self.spot = spot
        self.entry_timestamp = datetime.now(timezone.utc)
        self.exit_timestamp : datetime | None = None

    def get_ticket_id(self):
        return self.ticket_id

    def mark_exit(self):
        if self.exit_timestamp is None: 
            self.exit_timestamp = datetime.now(timezone.utc)
        

    