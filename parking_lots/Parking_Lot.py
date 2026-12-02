from parking_lots.Parking_Floor import ParkingFloor
from parking_lots.Vehicle import Vehicle
from parking_lots.Parking_Ticket import Ticket

class ParkingLot:
    def __init__(self, floors: list[ParkingFloor]):
        self.floors = floors
        self.active_tickets: dict[str, Ticket] = {}

    def park_vehicle(self,vehicle: Vehicle):
        for floor in self.floors:
            spot = floor.find_available_spot(vehicle)
            if spot is not None:
                ticket = Ticket(vehicle,spot)
                spot.park_vehicle(vehicle)
                self.active_tickets[ticket.get_ticket_id()] = ticket
                return ticket
        return None

    def unpark_vehicle(self, ticket_id: str):
        ticket = self.active_tickets[ticket_id]
        if ticket is None:
            raise ValueError(f"No active ticket with ID {ticket_id}")
        ticket.spot.unpark_vehicle()
        ticket.mark_exit()
        del self.active_tickets[ticket_id]
        return ticket

