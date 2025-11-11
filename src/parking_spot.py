"""Parking spot classes for the parking lot system."""
from abc import ABC
from typing import Optional
from .enums import ParkingSpotType
from .vehicle import Vehicle


class ParkingSpot(ABC):
    """Base class for parking spots."""
    
    def __init__(self, spot_id: str, spot_type: ParkingSpotType, floor_id: str):
        """Initialize a parking spot."""
        self.spot_id: str = spot_id
        self.spot_type: ParkingSpotType = spot_type
        self.floor_id: str = floor_id
        self.is_free: bool = True
        self.vehicle: Optional[Vehicle] = None
    
    def is_available(self) -> bool:
        """Check if the spot is available."""
        pass
    
    def assign_vehicle(self, vehicle: Vehicle) -> bool:
        """Assign a vehicle to this spot."""
        pass
    
    def remove_vehicle(self) -> None:
        """Remove the vehicle from this spot."""
        pass


class CompactSpot(ParkingSpot):
    """Compact parking spot for small vehicles."""
    
    def __init__(self, spot_id: str, floor_id: str):
        """Initialize a compact parking spot."""
        super().__init__(spot_id, ParkingSpotType.COMPACT, floor_id)


class LargeSpot(ParkingSpot):
    """Large parking spot for big vehicles."""
    
    def __init__(self, spot_id: str, floor_id: str):
        """Initialize a large parking spot."""
        super().__init__(spot_id, ParkingSpotType.LARGE, floor_id)


class HandicappedSpot(ParkingSpot):
    """Handicapped parking spot."""
    
    def __init__(self, spot_id: str, floor_id: str):
        """Initialize a handicapped parking spot."""
        super().__init__(spot_id, ParkingSpotType.HANDICAPPED, floor_id)


class MotorcycleSpot(ParkingSpot):
    """Motorcycle parking spot."""
    
    def __init__(self, spot_id: str, floor_id: str):
        """Initialize a motorcycle parking spot."""
        super().__init__(spot_id, ParkingSpotType.MOTORCYCLE, floor_id)


class ElectricSpot(ParkingSpot):
    """Electric vehicle parking spot with charging."""
    
    def __init__(self, spot_id: str, floor_id: str):
        """Initialize an electric parking spot."""
        super().__init__(spot_id, ParkingSpotType.ELECTRIC, floor_id)
