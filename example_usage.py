"""Example usage demonstrating the parking lot system structure."""
from datetime import datetime
from parking_lot import (
    ParkingLot, ParkingFloor, Car, Motorcycle, Truck,
    CompactSpot, LargeSpot, MotorcycleSpot,
    EntryPanel, ExitPanel, CashPayment, Person, Admin
)


def main():
    """Demonstrate the parking lot system setup."""
    # Create parking lot instance (Singleton pattern)
    parking_lot = ParkingLot.get_instance("City Center Parking", "123 Main St")
    
    # Create a person and admin account
    admin_person = Person("John Doe", "456 Admin Ave", "admin@parking.com", "555-0100")
    admin = Admin("admin", "password123", admin_person)
    
    # Create parking floors
    floor1 = ParkingFloor("F1", 1)
    floor2 = ParkingFloor("F2", 2)
    
    # Add parking spots to floors
    compact_spot1 = CompactSpot("F1-C001", "F1")
    compact_spot2 = CompactSpot("F1-C002", "F1")
    large_spot1 = LargeSpot("F1-L001", "F1")
    motorcycle_spot1 = MotorcycleSpot("F1-M001", "F1")
    
    floor1.add_parking_spot(compact_spot1)
    floor1.add_parking_spot(compact_spot2)
    floor1.add_parking_spot(large_spot1)
    floor1.add_parking_spot(motorcycle_spot1)
    
    # Add floors to parking lot
    admin.add_parking_floor(floor1)
    admin.add_parking_floor(floor2)
    
    # Create entry and exit panels
    entry_panel1 = EntryPanel("ENTRY-01")
    exit_panel1 = ExitPanel("EXIT-01")
    
    admin.add_entry_panel(entry_panel1)
    admin.add_exit_panel(exit_panel1)
    
    # Simulate vehicle entry
    car = Car("ABC-123")
    motorcycle = Motorcycle("XYZ-789")
    truck = Truck("TRK-456")
    
    # Get parking tickets
    car_ticket = parking_lot.get_new_parking_ticket(car, "ENTRY-01")
    motorcycle_ticket = parking_lot.get_new_parking_ticket(motorcycle, "ENTRY-01")
    
    # Process payment and exit
    if car_ticket:
        charges = parking_lot.calculate_parking_charges(car_ticket)
        payment = CashPayment(charges, "TXN-001", 20.0)
        payment.initiate_transaction()
        exit_panel1.process_payment(car_ticket, payment)
    
    print("Parking lot system structure created successfully!")


if __name__ == "__main__":
    main()
