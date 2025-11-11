"""Person class for the parking lot system."""
from typing import Optional


class Person:
    """Represents a person in the system."""
    
    def __init__(self, name: str, address: str, email: str, phone: str):
        """Initialize a person."""
        self.name: str = name
        self.address: str = address
        self.email: str = email
        self.phone: str = phone
