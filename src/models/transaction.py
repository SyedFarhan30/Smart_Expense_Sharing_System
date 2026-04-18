"""Transaction Model for Settlements"""
from typing import Optional
from datetime import datetime
from enum import Enum


class TransactionType(Enum):
    """Types of transactions"""
    PAYMENT = "payment"
    EXPENSE = "expense"
    SETTLEMENT = "settlement"


class Transaction:
    """Represents a financial transaction"""
    
    _id_counter = 10000
    
    def __init__(self,
                 from_user: int,
                 to_user: int,
                 amount: float,
                 transaction_type: str,
                 description: str = "",
                 related_expense_id: Optional[int] = None):
        """
        Initialize a Transaction
        
        Args:
            from_user: User ID who is paying
            to_user: User ID who is receiving
            amount: Transaction amount
            transaction_type: Type of transaction (payment, expense, settlement)
            description: Transaction description
            related_expense_id: Related expense ID if applicable
        """
        self.transaction_id = Transaction._id_counter
        Transaction._id_counter += 1
        self.from_user = from_user
        self.to_user = to_user
        self.amount = amount
        self.transaction_type = transaction_type
        self.description = description
        self.related_expense_id = related_expense_id
        self.created_at = datetime.now()
        self.is_settled = False
    
    def validate(self) -> bool:
        """Validate transaction"""
        return (self.amount > 0 and 
                self.from_user != self.to_user)
    
    def mark_settled(self) -> None:
        """Mark transaction as settled"""
        self.is_settled = True
    
    def get_details(self) -> dict:
        """Get transaction details as dictionary"""
        return {
            'transaction_id': self.transaction_id,
            'from_user': self.from_user,
            'to_user': self.to_user,
            'amount': self.amount,
            'transaction_type': self.transaction_type,
            'description': self.description,
            'related_expense_id': self.related_expense_id,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'is_settled': self.is_settled
        }
    
    def __str__(self) -> str:
        return f"Transaction({self.from_user} -> {self.to_user}: {self.amount})"
    
    def __repr__(self) -> str:
        return f"Transaction({self.from_user}, {self.to_user}, {self.amount})"
