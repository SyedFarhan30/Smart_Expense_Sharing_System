"""Expense Model"""
from typing import Dict, List, Literal
from datetime import datetime
from enum import Enum


class SplitType(Enum):
    """Types of expense splits"""
    EQUAL = "equal"
    EXACT = "exact"
    PERCENTAGE = "percentage"


class Expense:
    """Represents a shared expense"""
    
    _id_counter = 5000
    
    def __init__(self, 
                 group_id: int,
                 paid_by: int,
                 amount: float,
                 description: str,
                 split_type: str = "equal",
                 participants: List[int] = None):
        """
        Initialize an Expense
        
        Args:
            group_id: ID of the group
            paid_by: User ID who paid for the expense
            amount: Total expense amount
            description: Description of the expense
            split_type: Type of split (equal, exact, percentage)
            participants: List of user IDs participating in the expense
        """
        self.expense_id = Expense._id_counter
        Expense._id_counter += 1
        self.group_id = group_id
        self.paid_by = paid_by
        self.amount = amount
        self.description = description
        self.split_type = split_type
        self.participants = participants or []
        self.splits: Dict[int, float] = {}  # user_id -> split amount
        self.created_at = datetime.now()
        self.is_settled = False
    
    def validate_amount(self) -> bool:
        """Validate expense amount"""
        return self.amount > 0
    
    def set_equal_split(self, participants: List[int]) -> bool:
        """Set equal split among participants - ALGORITHM 1: Simple Equal Split"""
        if not participants or len(participants) == 0:
            return False
        
        if self.amount <= 0:
            return False
        
        split_amount = self.amount / len(participants)
        self.participants = participants
        self.splits = {user_id: split_amount for user_id in participants}
        self.split_type = "equal"
        return True
    
    def set_exact_split(self, splits: Dict[int, float]) -> bool:
        """Set exact split amounts - ALGORITHM 1: Exact Amount Split"""
        # Validate that splits sum to approximately the amount
        total = sum(splits.values())
        if abs(total - self.amount) > 0.01:  # Allow for floating point errors
            return False
        
        if any(amount < 0 for amount in splits.values()):
            return False
        
        self.participants = list(splits.keys())
        self.splits = splits
        self.split_type = "exact"
        return True
    
    def set_percentage_split(self, percentages: Dict[int, float]) -> bool:
        """Set percentage-based split - ALGORITHM 1: Percentage Split"""
        # Validate that percentages sum to 100
        total_percentage = sum(percentages.values())
        if abs(total_percentage - 100) > 0.01:
            return False
        
        if any(pct < 0 for pct in percentages.values()):
            return False
        
        self.participants = list(percentages.keys())
        self.splits = {user_id: (pct / 100) * self.amount 
                       for user_id, pct in percentages.items()}
        self.split_type = "percentage"
        return True
    
    def get_split_for_user(self, user_id: int) -> float:
        """Get split amount for a specific user"""
        return self.splits.get(user_id, 0)
    
    def get_details(self) -> dict:
        """Get expense details as dictionary"""
        return {
            'expense_id': self.expense_id,
            'group_id': self.group_id,
            'paid_by': self.paid_by,
            'amount': self.amount,
            'description': self.description,
            'split_type': self.split_type,
            'participants': self.participants,
            'splits': self.splits,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'is_settled': self.is_settled
        }
    
    def __str__(self) -> str:
        return f"Expense({self.expense_id}, {self.description}, {self.amount})"
    
    def __repr__(self) -> str:
        return f"Expense({self.description}, {self.amount})"
