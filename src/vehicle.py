"""Vehicle classes for the parking lot system."""
from abc import ABC
from typing import Optional
from .enums import VehicleType


class Vehicle(ABC):
    """Base class for all vehicles."""
    
    def __init__(self, license_plate: str, vehicle_type: VehicleType):
        """Initialize a vehicle."""
        self.license_plate: str = license_plate
        self.vehicle_type: VehicleType = vehicle_type
        self.ticket: Optional['ParkingTicket'] = None
    
    def assign_ticket(self, ticket: 'ParkingTicket') -> None:
        """Assign a parking ticket to this vehicle."""
        pass


class Car(Vehicle):
    """Represents a car."""
    
    def __init__(self, license_plate: str):
        """Initialize a car."""
        super().__init__(license_plate, VehicleType.CAR)


class Motorcycle(Vehicle):
    """Represents a motorcycle."""
    
    def __init__(self, license_plate: str):
        """Initialize a motorcycle."""
        super().__init__(license_plate, VehicleType.MOTORCYCLE)


class Truck(Vehicle):
    """Represents a truck."""
    
    def __init__(self, license_plate: str):
        """Initialize a truck."""
        super().__init__(license_plate, VehicleType.TRUCK)


class Van(Vehicle):
    """Represents a van."""
    
    def __init__(self, license_plate: str):
        """Initialize a van."""
        super().__init__(license_plate, VehicleType.VAN)


class ElectricCar(Vehicle):
    """Represents an electric car."""
    
    def __init__(self, license_plate: str):
        """Initialize an electric car."""
        super().__init__(license_plate, VehicleType.ELECTRIC)
