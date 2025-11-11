"""Entry and exit panel classes for the parking lot system."""
from abc import ABC
from datetime import datetime
from typing import Optional


class Panel(ABC):
    """Base class for entry and exit panels."""
    
    def __init__(self, panel_id: str):
        """Initialize a panel."""
        self.panel_id: str = panel_id


class EntryPanel(Panel):
    """Entry panel for vehicles entering the parking lot."""
    
    def __init__(self, panel_id: str):
        """Initialize an entry panel."""
        super().__init__(panel_id)
    
    def print_ticket(self, vehicle: 'Vehicle', spot: 'ParkingSpot') -> Optional['ParkingTicket']:
        """Print a parking ticket for the vehicle."""
        pass
    
    def scan_vehicle(self) -> Optional['Vehicle']:
        """Scan vehicle entering the lot."""
        pass


class ExitPanel(Panel):
    """Exit panel for vehicles exiting the parking lot."""
    
    def __init__(self, panel_id: str):
        """Initialize an exit panel."""
        super().__init__(panel_id)
    
    def scan_ticket(self, ticket_number: str) -> Optional['ParkingTicket']:
        """Scan parking ticket."""
        pass
    
    def process_payment(self, ticket: 'ParkingTicket', payment: 'Payment') -> bool:
        """Process payment for the ticket."""
        pass
    
    def open_gate(self) -> None:
        """Open exit gate."""
        pass
