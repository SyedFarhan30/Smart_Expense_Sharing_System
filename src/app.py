"""Main Application Manager"""
from typing import Dict, List, Optional, Tuple
from src.services.user_service import UserService
from src.services.group_service import GroupService
from src.services.expense_service import ExpenseService
from src.services.balance_calculator import BalanceCalculator
from src.services.settlement_engine import SettlementEngine
from src.models.transaction import Transaction


class ExpenseSharingApp:
    """Main application coordinator for expense sharing system"""
    
    def __init__(self):
        """Initialize the application"""
        self.user_service = UserService()
        self.group_service = GroupService()
        self.expense_service = ExpenseService()
        self.balance_calculator = BalanceCalculator()
        self.settlement_engine = SettlementEngine()
        self.transactions: Dict[int, Transaction] = {}
    
    # User Management Methods
    def create_user(self, name: str, email: str, phone_numbers: List[str] = None):
        """Create a new user"""
        return self.user_service.create_user(name, email, phone_numbers)
    
    def add_phone_to_user(self, user_id: int, phone: str) -> bool:
        """Add phone to user"""
        return self.user_service.add_phone_to_user(user_id, phone)
    
    def get_user(self, user_id: int):
        """Get user by ID"""
        return self.user_service.get_user(user_id)
    
    def get_all_users(self) -> List:
        """Get all users"""
        return self.user_service.get_all_users()
    
    # Group Management Methods
    def create_group(self, name: str, admin_id: int, description: str = ""):
        """Create a new group"""
        return self.group_service.create_group(name, admin_id, description)
    
    def add_member_to_group(self, group_id: int, user_id: int) -> bool:
        """Add member to group"""
        return self.group_service.add_member_to_group(group_id, user_id)
    
    def remove_member_from_group(self, group_id: int, user_id: int) -> bool:
        """Remove member from group"""
        return self.group_service.remove_member_from_group(group_id, user_id)
    
    def get_group(self, group_id: int):
        """Get group by ID"""
        return self.group_service.get_group(group_id)
    
    def get_user_groups(self, user_id: int) -> List:
        """Get groups of a user"""
        return self.group_service.get_user_groups(user_id)
    
    # Expense Management Methods
    def add_expense(self, group_id: int, paid_by: int, amount: float,
                    description: str, split_type: str = "equal",
                    participants: List[int] = None):
        """Add expense to a group"""
        return self.expense_service.create_expense(
            group_id, paid_by, amount, description, split_type, participants
        )
    
    def set_equal_split(self, expense_id: int, participants: List[int]) -> bool:
        """Set equal split for expense"""
        return self.expense_service.set_equal_split(expense_id, participants)
    
    def set_exact_split(self, expense_id: int, splits: Dict[int, float]) -> bool:
        """Set exact split for expense"""
        return self.expense_service.set_exact_split(expense_id, splits)
    
    def set_percentage_split(self, expense_id: int, percentages: Dict[int, float]) -> bool:
        """Set percentage split for expense"""
        return self.expense_service.set_percentage_split(expense_id, percentages)
    
    def get_group_expenses(self, group_id: int) -> List:
        """Get expenses in a group"""
        return self.expense_service.get_group_expenses(group_id)
    
    # Balance and Settlement Methods
    def get_group_balances(self, group_id: int) -> Dict[int, float]:
        """Get balance information for a group"""
        expenses = {e.expense_id: e 
                   for e in self.expense_service.get_group_expenses(group_id)}
        return self.balance_calculator.calculate_balances(expenses)
    
    def get_who_owes_whom(self, group_id: int) -> Dict:
        """Get detailed who owes whom information"""
        balances = self.get_group_balances(group_id)
        user_names = {u.user_id: u.name for u in self.user_service.get_all_users()}
        return self.balance_calculator.get_who_owes_whom(balances, user_names)
    
    def simplify_and_settle(self, group_id: int) -> Dict:
        """Get optimized settlement plan for a group"""
        balances = self.get_group_balances(group_id)
        settlements = self.settlement_engine.simplify_debts(balances)
        user_names = {u.user_id: u.name for u in self.user_service.get_all_users()}
        
        return {
            'balances': balances,
            'settlements': settlements,
            'settlement_count': len(settlements),
            'summary': self.settlement_engine.get_settlement_summary(
                balances, settlements, user_names
            )
        }
    
    def record_payment(self, from_user: int, to_user: int, amount: float,
                      description: str = "") -> Optional[Transaction]:
        """Record a payment/settlement between two users"""
        transaction = Transaction(
            from_user, to_user, amount,
            "settlement", description
        )
        
        if transaction.validate():
            self.transactions[transaction.transaction_id] = transaction
            transaction.mark_settled()
            return transaction
        
        return None
    
    def get_group_summary(self, group_id: int) -> Dict:
        """Get comprehensive summary of a group"""
        group = self.group_service.get_group(group_id)
        if not group:
            return {}
        
        user_names = {u.user_id: u.name for u in self.user_service.get_all_users()}
        expenses = self.expense_service.get_group_expenses(group_id)
        balances = self.get_group_balances(group_id)
        
        return {
            'group_id': group_id,
            'group_name': group.name,
            'members': group.get_members(),
            'member_count': group.get_member_count(),
            'total_expenses': len(expenses),
            'total_amount': sum(e.amount for e in expenses),
            'balances': balances,
            'who_owes_whom': self.get_who_owes_whom(group_id),
            'member_details': {
                uid: {
                    'name': user_names.get(uid, f"User {uid}"),
                    'balance': balances.get(uid, 0)
                }
                for uid in group.get_members()
            }
        }
    
    def check_circular_debt(self, group_id: int) -> bool:
        """Check if there's circular debt in a group"""
        balances = self.get_group_balances(group_id)
        transactions = self.balance_calculator.get_transactions_needed(balances)
        return self.balance_calculator.has_circular_debt(transactions)
