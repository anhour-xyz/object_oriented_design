from parking_lots.Vehicle import Car
from parking_lots.Parking_Floor import ParkingFloor
from parking_lots.Parking_Spot import ParkingSpot
from parking_lots.Vehicle_Size import Vehicle_Size
from parking_lots.Parking_Lot import ParkingLot


def main():
    floor = ParkingFloor(1,[ParkingSpot("S1", Vehicle_Size.SMALL), ParkingSpot("M1", Vehicle_Size.MEDIUM)])
    lot = ParkingLot([floor])
    car = Car('123')
    ticket = lot.park_vehicle(car)
    if ticket is None: 
        print("No suitable spot available")
        return
    print(f"Parked {car.get_license_plate()} in {ticket.spot.get_spot_id()}") 

    closed_ticket = lot.unpark_vehicle(ticket.get_ticket_id())
    print(f"Exited at {closed_ticket.exit_timestamp}")
    



if __name__ == "__main__":
    main()
