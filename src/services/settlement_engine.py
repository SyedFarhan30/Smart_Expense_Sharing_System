"""Settlement Engine - Complex Algorithm 3: Debt Simplification"""
from typing import Dict, List, Tuple, Set
from collections import defaultdict
import heapq


class SettlementEngine:
    """
    ALGORITHM 3: Debt Simplification and Settlement Engine
    Simplifies and optimizes settlements by reducing the number of transactions.
    Uses greedy algorithm and payment optimization.
    """
    
    @staticmethod
    def simplify_debts(balances: Dict[int, float]) -> List[Tuple[int, int, float]]:
        """
        Simplify debts to minimize number of transactions
        
        Algorithm:
        1. Calculate net balance for each user
        2. Use greedy approach: match users with maximum debt and maximum credit
        3. Settle in one transaction, move to next pair
        4. This reduces O(n²) transactions to O(n) or O(n log n)
        
        Args:
            balances: Dictionary of user_id -> net_balance
            
        Returns:
            List of (from_user, to_user, amount) tuples representing optimal settlements
        """
        # Round all balances to avoid floating point issues
        balances = {uid: round(bal, 2) for uid, bal in balances.items()}
        
        # Separate into debtors and creditors with their amounts
        debtors = []  # Max heap for debtors (using negative values)
        creditors = []  # Min heap for creditors
        
        for uid, balance in balances.items():
            if balance < -0.01:  # User owes money
                heapq.heappush(debtors, (balance, uid))  # Negative, so naturally max heap
            elif balance > 0.01:  # User is owed money
                heapq.heappush(creditors, (-balance, uid))  # Negative for max heap
        
        settlements = []
        
        # Greedy settlement
        while debtors and creditors:
            debt_amount, debtor_id = heapq.heappop(debtors)
            debt_amount = -debt_amount  # Convert back to positive
            
            credit_amount, creditor_id = heapq.heappop(creditors)
            credit_amount = -credit_amount  # Convert back to positive
            
            # Settle minimum of the two
            settlement = min(debt_amount, credit_amount)
            settlement = round(settlement, 2)
            
            if settlement > 0.01:
                settlements.append((debtor_id, creditor_id, settlement))
            
            # Push back if not fully settled
            remaining_debt = round(debt_amount - settlement, 2)
            remaining_credit = round(credit_amount - settlement, 2)
            
            if remaining_debt > 0.01:
                heapq.heappush(debtors, (-remaining_debt, debtor_id))
            
            if remaining_credit > 0.01:
                heapq.heappush(creditors, (-remaining_credit, creditor_id))
        
        return settlements
    
    @staticmethod
    def apply_partial_settlement(balances: Dict[int, float], 
                                 from_user: int, 
                                 to_user: int, 
                                 amount: float) -> bool:
        """
        Apply a partial settlement between two users
        
        Args:
            balances: Dictionary of user_id -> net_balance (to be updated)
            from_user: User paying
            to_user: User receiving
            amount: Amount to settle
            
        Returns:
            True if settlement was successful, False if invalid
        """
        amount = round(amount, 2)
        
        if amount <= 0:
            return False
        
        if from_user not in balances or to_user not in balances:
            return False
        
        # Check if from_user actually owes (or positive balance is less than amount to pay)
        if balances[from_user] > -0.01:  # from_user should have negative balance (owe money)
            return False
        
        # Check if to_user is owed
        if balances[to_user] < 0.01:  # to_user should have positive balance
            return False
        
        # Check if amount doesn't exceed what's owed or what's due
        if abs(balances[from_user]) < amount - 0.01:  # Owes less than settlement amount
            return False
        
        if balances[to_user] < amount - 0.01:  # Due less than settlement amount
            return False
        
        # Apply settlement
        balances[from_user] = round(balances[from_user] + amount, 2)
        balances[to_user] = round(balances[to_user] - amount, 2)
        
        return True
    
    @staticmethod
    def get_settlement_summary(balances: Dict[int, float], 
                              transactions: List[Tuple[int, int, float]],
                              user_names: Dict[int, str] = None) -> Dict:
        """
        Get summary of all settlements
        
        Args:
            balances: Current balances
            transactions: List of settlement transactions
            user_names: Optional user_id -> name mapping
            
        Returns:
            Dictionary with settlement summary
        """
        summary = {
            'total_transactions': len(transactions),
            'transactions': [],
            'remaining_balances': balances
        }
        
        for from_user, to_user, amount in transactions:
            from_name = user_names.get(from_user, f"User {from_user}") if user_names else f"User {from_user}"
            to_name = user_names.get(to_user, f"User {to_user}") if user_names else f"User {to_user}"
            
            summary['transactions'].append({
                'from': from_name,
                'from_id': from_user,
                'to': to_name,
                'to_id': to_user,
                'amount': round(amount, 2)
            })
        
        return summary
    
    @staticmethod
    def calculate_settlement_efficiency(original_transactions: List[Tuple[int, int, float]],
                                       simplified_transactions: List[Tuple[int, int, float]]) -> Dict:
        """
        Calculate efficiency of debt simplification
        
        Args:
            original_transactions: Original settlement transactions
            simplified_transactions: Simplified settlement transactions
            
        Returns:
            Dictionary with efficiency metrics
        """
        original_total = sum(amt for _, _, amt in original_transactions)
        simplified_total = sum(amt for _, _, amt in simplified_transactions)
        
        return {
            'original_transaction_count': len(original_transactions),
            'simplified_transaction_count': len(simplified_transactions),
            'transactions_reduced': len(original_transactions) - len(simplified_transactions),
            'reduction_percentage': round(
                ((len(original_transactions) - len(simplified_transactions)) / len(original_transactions) * 100) 
                if original_transactions else 0, 2
            ),
            'original_total_amount': round(original_total, 2),
            'simplified_total_amount': round(simplified_total, 2),
            'amount_matched': round(min(original_total, simplified_total), 2)
        }
