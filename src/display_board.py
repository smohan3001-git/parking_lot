"""Display board class for the parking lot system."""
from typing import Dict
from .enums import ParkingSpotType


class DisplayBoard:
    """Display board showing available parking spots."""
    
    def __init__(self, board_id: str, floor_id: str):
        """Initialize a display board."""
        self.board_id: str = board_id
        self.floor_id: str = floor_id
        self.available_spots: Dict[ParkingSpotType, int] = {}
    
    def update_display(self, spot_type: ParkingSpotType, count: int) -> None:
        """Update the display with available spot count."""
        pass
    
    def show_free_spots(self) -> Dict[ParkingSpotType, int]:
        """Show all free spots by type."""
        pass
