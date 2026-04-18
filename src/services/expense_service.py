"""Expense Service for managing expenses"""
from typing import List, Optional, Dict
from src.models.expense import Expense
from src.utils.validator import Validator


class ExpenseService:
    """Service for managing expenses"""
    
    def __init__(self):
        """Initialize ExpenseService"""
        self.expenses: Dict[int, Expense] = {}
        self.group_expenses: Dict[int, List[int]] = {}  # group_id -> list of expense_ids
    
    def create_expense(self,
                       group_id: int,
                       paid_by: int,
                       amount: float,
                       description: str,
                       split_type: str = "equal",
                       participants: List[int] = None) -> Optional[Expense]:
        """
        Create a new expense
        
        Args:
            group_id: ID of the group
            paid_by: User ID who paid
            amount: Total amount
            description: Expense description
            split_type: Type of split (equal, exact, percentage)
            participants: List of participants
            
        Returns:
            Expense object if successful, None otherwise
        """
        if not Validator.validate_amount(amount):
            raise ValueError("Invalid amount")
        
        if not Validator.validate_string(description, 1, 500):
            raise ValueError("Invalid description")
        
        if split_type not in ["equal", "exact", "percentage"]:
            raise ValueError("Invalid split type")
        
        # Create expense
        expense = Expense(group_id, paid_by, amount, description, split_type, participants)
        
        # Initialize splits based on split type
        if split_type == "equal" and participants:
            if not expense.set_equal_split(participants):
                raise ValueError("Failed to set equal split")
        
        # Store expense
        self.expenses[expense.expense_id] = expense
        
        # Track in group
        if group_id not in self.group_expenses:
            self.group_expenses[group_id] = []
        self.group_expenses[group_id].append(expense.expense_id)
        
        return expense
    
    def get_expense(self, expense_id: int) -> Optional[Expense]:
        """Get expense by ID"""
        return self.expenses.get(expense_id)
    
    def get_all_expenses(self) -> List[Expense]:
        """Get all expenses"""
        return list(self.expenses.values())
    
    def get_group_expenses(self, group_id: int) -> List[Expense]:
        """Get all expenses in a group"""
        expense_ids = self.group_expenses.get(group_id, [])
        return [self.expenses[eid] for eid in expense_ids if eid in self.expenses]
    
    def set_equal_split(self, expense_id: int, participants: List[int]) -> bool:
        """Set equal split for an expense"""
        expense = self.get_expense(expense_id)
        if expense:
            return expense.set_equal_split(participants)
        return False
    
    def set_exact_split(self, expense_id: int, splits: Dict[int, float]) -> bool:
        """Set exact split for an expense"""
        expense = self.get_expense(expense_id)
        if expense:
            return expense.set_exact_split(splits)
        return False
    
    def set_percentage_split(self, expense_id: int, percentages: Dict[int, float]) -> bool:
        """Set percentage split for an expense"""
        expense = self.get_expense(expense_id)
        if expense:
            return expense.set_percentage_split(percentages)
        return False
    
    def get_expense_details(self, expense_id: int) -> Optional[dict]:
        """Get expense details"""
        expense = self.get_expense(expense_id)
        return expense.get_details() if expense else None
    
    def delete_expense(self, expense_id: int) -> bool:
        """Delete an expense"""
        if expense_id in self.expenses:
            expense = self.expenses[expense_id]
            if expense.group_id in self.group_expenses:
                if expense_id in self.group_expenses[expense.group_id]:
                    self.group_expenses[expense.group_id].remove(expense_id)
            del self.expenses[expense_id]
            return True
        return False
