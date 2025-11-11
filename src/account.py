"""Account classes for the parking lot system."""
from abc import ABC
from typing import Optional
from .enums import AccountStatus


class Account(ABC):
    """Base class for all accounts."""
    
    def __init__(self, user_name: str, password: str, person: 'Person'):
        """Initialize an account."""
        self.user_name: str = user_name
        self.password: str = password
        self.person: 'Person' = person
        self.status: AccountStatus = AccountStatus.ACTIVE
    
    def reset_password(self, new_password: str) -> None:
        """Reset account password."""
        pass


class Admin(Account):
    """Admin account with full system access."""
    
    def __init__(self, user_name: str, password: str, person: 'Person'):
        """Initialize an admin account."""
        super().__init__(user_name, password, person)
    
    def add_parking_floor(self, floor: 'ParkingFloor') -> bool:
        """Add a new parking floor."""
        pass
    
    def add_parking_spot(self, floor_id: str, spot: 'ParkingSpot') -> bool:
        """Add a parking spot to a floor."""
        pass
    
    def add_entry_panel(self, panel: 'EntryPanel') -> bool:
        """Add an entry panel."""
        pass
    
    def add_exit_panel(self, panel: 'ExitPanel') -> bool:
        """Add an exit panel."""
        pass


class ParkingAttendant(Account):
    """Parking attendant account."""
    
    def __init__(self, user_name: str, password: str, person: 'Person'):
        """Initialize a parking attendant account."""
        super().__init__(user_name, password, person)
    
    def process_ticket(self, ticket_number: str) -> bool:
        """Process a parking ticket."""
        pass
