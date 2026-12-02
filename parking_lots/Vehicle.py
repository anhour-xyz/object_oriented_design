from parking_lots.Vehicle_Size import Vehicle_Size

class Vehicle:
    def __init__(self, license_plate:str, size: Vehicle_Size):
        self.license_plate = license_plate
        self.size = size

    def get_license_plate(self):
        return self.license_plate

    def get_vehicle_type(self):
        return self.vehicle_type

    def get_size(self):
        return self.size

class Car(Vehicle):
    def __init__(self, license_plate: str):
        super().__init__(license_plate, Vehicle_Size.MEDIUM)

class Truck(Vehicle):
    def __init__(self, license_plate: str):
        super().__init__(license_plate, Vehicle_Size.LARGE)

class Bike(Vehicle):
    def __init__(self, license_plate: str):
        super().__init__(license_plate, Vehicle_Size.SMALL)
