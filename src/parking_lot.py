"""Main parking lot class for the parking lot system."""
from typing import Dict, List, Optional
from datetime import datetime
from .parking_floor import ParkingFloor
from .panel import EntryPanel, ExitPanel
from .parking_ticket import ParkingTicket
from .vehicle import Vehicle
from .parking_spot import ParkingSpot
from .enums import VehicleType, ParkingTicketStatus


class ParkingLot:
    """Main parking lot management system."""
    
    _instance = None
    
    def __new__(cls, name: str, address: str):
        """Singleton pattern implementation."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self, name: str, address: str):
        """Initialize the parking lot."""
        if not hasattr(self, 'initialized'):
            self.name: str = name
            self.address: str = address
            self.parking_floors: Dict[str, ParkingFloor] = {}
            self.entry_panels: Dict[str, EntryPanel] = {}
            self.exit_panels: Dict[str, ExitPanel] = {}
            self.active_tickets: Dict[str, ParkingTicket] = {}
            self.hourly_rate: float = 5.0
            self.initialized = True
    
    @classmethod
    def get_instance(cls, name: str = "Default Parking Lot", 
                     address: str = "Default Address") -> 'ParkingLot':
        """Get the singleton instance of ParkingLot."""
        pass
    
    def add_parking_floor(self, floor: ParkingFloor) -> bool:
        """Add a parking floor to the lot."""
        pass
    
    def add_entry_panel(self, panel: EntryPanel) -> bool:
        """Add an entry panel."""
        pass
    
    def add_exit_panel(self, panel: ExitPanel) -> bool:
        """Add an exit panel."""
        pass
    
    def get_new_parking_ticket(self, vehicle: Vehicle, 
                              entry_panel_id: str) -> Optional[ParkingTicket]:
        """Issue a new parking ticket."""
        pass
    
    def is_full(self, vehicle_type: VehicleType) -> bool:
        """Check if parking lot is full for a vehicle type."""
        pass
    
    def process_exit(self, ticket_number: str) -> bool:
        """Process vehicle exit."""
        pass
    
    def calculate_parking_charges(self, ticket: ParkingTicket) -> float:
        """Calculate parking charges for a ticket."""
        pass
