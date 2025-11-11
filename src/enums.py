"""Enums and constants for the parking lot system."""
from enum import Enum


class VehicleType(Enum):
    """Types of vehicles that can be parked."""
    CAR = "car"
    MOTORCYCLE = "motorcycle"
    TRUCK = "truck"
    VAN = "van"
    ELECTRIC = "electric"


class ParkingSpotType(Enum):
    """Types of parking spots available."""
    COMPACT = "compact"
    LARGE = "large"
    HANDICAPPED = "handicapped"
    MOTORCYCLE = "motorcycle"
    ELECTRIC = "electric"


class ParkingTicketStatus(Enum):
    """Status of a parking ticket."""
    ACTIVE = "active"
    PAID = "paid"
    LOST = "lost"


class PaymentStatus(Enum):
    """Status of a payment."""
    COMPLETED = "completed"
    PENDING = "pending"
    DECLINED = "declined"
    CANCELLED = "cancelled"
    REFUNDED = "refunded"


class AccountStatus(Enum):
    """Status of an account."""
    ACTIVE = "active"
    BLOCKED = "blocked"
    BANNED = "banned"
    CLOSED = "closed"
