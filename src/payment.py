"""Payment classes for the parking lot system."""
from abc import ABC
from datetime import datetime
from .enums import PaymentStatus


class Payment(ABC):
    """Base class for all payment methods."""
    
    def __init__(self, amount: float, transaction_id: str):
        """Initialize a payment."""
        self.amount: float = amount
        self.transaction_id: str = transaction_id
        self.timestamp: datetime = datetime.now()
        self.status: PaymentStatus = PaymentStatus.PENDING
    
    def initiate_transaction(self) -> bool:
        """Initiate the payment transaction."""
        pass


class CashPayment(Payment):
    """Cash payment method."""
    
    def __init__(self, amount: float, transaction_id: str, cash_tendered: float):
        """Initialize a cash payment."""
        super().__init__(amount, transaction_id)
        self.cash_tendered: float = cash_tendered
    
    def calculate_change(self) -> float:
        """Calculate change to return."""
        pass


class CreditCardPayment(Payment):
    """Credit card payment method."""
    
    def __init__(self, amount: float, transaction_id: str, 
                 card_number: str, cardholder_name: str):
        """Initialize a credit card payment."""
        super().__init__(amount, transaction_id)
        self.card_number: str = card_number
        self.cardholder_name: str = cardholder_name
    
    def verify_card(self) -> bool:
        """Verify credit card details."""
        pass


class MobilePayment(Payment):
    """Mobile payment method (Apple Pay, Google Pay, etc.)."""
    
    def __init__(self, amount: float, transaction_id: str, 
                 mobile_number: str, provider: str):
        """Initialize a mobile payment."""
        super().__init__(amount, transaction_id)
        self.mobile_number: str = mobile_number
        self.provider: str = provider
    
    def send_notification(self) -> bool:
        """Send payment notification."""
        pass
