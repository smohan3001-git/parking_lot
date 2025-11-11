# Parking Lot Management System

A comprehensive object-oriented design and implementation of a parking lot management system in Python.

## Features

This system implements a complete parking lot with support for:
- Multiple vehicle types (Car, Motorcycle, Truck, Van, Electric)
- Different parking spot types (Compact, Large, Handicapped, Motorcycle, Electric)
- Multiple floors with display boards
- Entry/exit panels for access control
- Ticket management and payment processing
- Admin and attendant role-based access

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd parking_lot
```

2. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the example:
```bash
python example_usage.py
```

## Class Structure and Relationships

### Core Domain Classes

#### 1. **Vehicle Hierarchy** (Inheritance)
```
Vehicle (ABC)
├── Car
├── Motorcycle
├── Truck
├── Van
└── ElectricCar
```
- Base class: `Vehicle`
- Relationship: Each vehicle has a parking ticket (Composition)

#### 2. **Parking Spot Hierarchy** (Inheritance)
```
ParkingSpot (ABC)
├── CompactSpot
├── LargeSpot
├── HandicappedSpot
├── MotorcycleSpot
└── ElectricSpot
```
- Base class: `ParkingSpot`
- Relationship: Each spot contains a vehicle when occupied (Composition)

#### 3. **Payment Hierarchy** (Inheritance)
```
Payment (ABC)
├── CashPayment
├── CreditCardPayment
└── MobilePayment
```
- Base class: `Payment`
- Used for processing parking charges

#### 4. **Account Hierarchy** (Inheritance)
```
Account (ABC)
├── Admin
└── ParkingAttendant
```
- Base class: `Account`
- Relationship: Each account has a Person (Composition)

### System Management Classes

#### 5. **ParkingLot** (Singleton)
- **Pattern**: Singleton (only one instance exists)
- **Composition**: Contains multiple ParkingFloors, EntryPanels, ExitPanels
- **Manages**: Active tickets, system-wide operations

#### 6. **ParkingFloor**
- **Composition**: Contains multiple ParkingSpots, one DisplayBoard
- **Aggregation**: Part of ParkingLot

#### 7. **ParkingTicket**
- **Composition**: Contains references to Vehicle, ParkingSpot, Payment
- **Managed by**: ParkingLot

### Supporting Classes

#### 8. **Panel Hierarchy**
```
Panel (ABC)
├── EntryPanel
└── ExitPanel
```
- Entry points for vehicles to enter/exit

#### 9. **Person**
- Contains personal information
- Used by Account classes

#### 10. **DisplayBoard**
- Shows available parking spots on each floor
- One per ParkingFloor

### Enumerations

#### 11. **Enums**
- `VehicleType`: CAR, MOTORCYCLE, TRUCK, VAN, ELECTRIC
- `ParkingSpotType`: COMPACT, LARGE, HANDICAPPED, MOTORCYCLE, ELECTRIC
- `ParkingTicketStatus`: ACTIVE, PAID, LOST
- `PaymentStatus`: COMPLETED, PENDING, DECLINED, CANCELLED, REFUNDED
- `AccountStatus`: ACTIVE, BLOCKED, BANNED, CLOSED

## Key Relationships

### Inheritance
- Vehicle → Car, Motorcycle, Truck, Van, ElectricCar
- ParkingSpot → CompactSpot, LargeSpot, HandicappedSpot, MotorcycleSpot, ElectricSpot
- Payment → CashPayment, CreditCardPayment, MobilePayment
- Account → Admin, ParkingAttendant
- Panel → EntryPanel, ExitPanel

### Composition (Strong "has-a")
- ParkingLot **has** ParkingFloors, EntryPanels, ExitPanels
- ParkingFloor **has** ParkingSpots, DisplayBoard
- ParkingSpot **has** Vehicle (when occupied)
- ParkingTicket **has** Vehicle, ParkingSpot, Payment
- Account **has** Person
- Vehicle **has** ParkingTicket

### Association
- Admin manages ParkingLot operations
- ParkingAttendant processes tickets
- EntryPanel issues ParkingTickets
- ExitPanel processes payments

## Design Patterns Used

1. **Singleton Pattern**: ParkingLot (ensures one instance)
2. **Abstract Factory Pattern**: Vehicle and ParkingSpot hierarchies
3. **Strategy Pattern**: Payment methods (different payment strategies)
4. **Composition over Inheritance**: Extensive use of composition for flexibility

## Key Operations

### Entry Flow
1. Vehicle arrives at EntryPanel
2. EntryPanel finds available spot
3. System creates ParkingTicket
4. Vehicle assigned to ParkingSpot
5. DisplayBoard updated

### Exit Flow
1. Vehicle arrives at ExitPanel
2. ExitPanel scans ticket
3. System calculates charges
4. Payment processed
5. Spot freed, DisplayBoard updated
6. Gate opens

## File Structure
```
src/parking_lot/
├── __init__.py          # Package exports
├── enums.py             # All enumerations
├── person.py            # Person class
├── vehicle.py           # Vehicle hierarchy
├── parking_spot.py      # ParkingSpot hierarchy
├── parking_ticket.py    # ParkingTicket class
├── payment.py           # Payment hierarchy
├── account.py           # Account hierarchy
├── panel.py             # Entry/Exit panels
├── display_board.py     # DisplayBoard class
├── parking_floor.py     # ParkingFloor class
└── parking_lot.py       # ParkingLot (main system)
```

## Usage Example

See `src/example_usage.py` for a demonstration of how to set up and use the parking lot system.

## Notes

- All methods have `pass` implementations (placeholder for actual logic)
- Type hints are used throughout for clarity
- Forward references (strings) used to avoid circular imports
- Abstract base classes (ABC) define interfaces for extensibility
