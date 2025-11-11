"""Parking ticket class for the parking lot system."""
from datetime import datetime
from typing import Optional
from .enums import ParkingTicketStatus


class ParkingTicket:
    """Represents a parking ticket."""
    
    def __init__(self, ticket_number: str, issued_at: datetime, 
                 parking_spot: 'ParkingSpot', vehicle: 'Vehicle',
                 entry_panel_id: str):
        """Initialize a parking ticket."""
        self.ticket_number: str = ticket_number
        self.issued_at: datetime = issued_at
        self.paid_at: Optional[datetime] = None
        self.status: ParkingTicketStatus = ParkingTicketStatus.ACTIVE
        self.parking_spot: 'ParkingSpot' = parking_spot
        self.vehicle: 'Vehicle' = vehicle
        self.entry_panel_id: str = entry_panel_id
        self.payment: Optional['Payment'] = None
    
    def calculate_charges(self) -> float:
        """Calculate parking charges."""
        pass
    
    def mark_as_paid(self, payment: 'Payment') -> None:
        """Mark the ticket as paid."""
        pass
