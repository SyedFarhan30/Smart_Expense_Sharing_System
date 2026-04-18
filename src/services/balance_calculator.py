"""Balance Calculator - Complex Algorithm 2: Balance Tracking"""
from typing import Dict, List, Tuple, Set
from collections import defaultdict


class BalanceCalculator:
    """
    ALGORITHM 2: Balance Calculation Engine
    Calculates who owes whom and tracks net balances.
    Handles circular debts and tracks individual settlements.
    """
    
    @staticmethod
    def calculate_balances(expenses: Dict[int, 'Expense']) -> Dict[int, float]:
        """
        Calculate net balance for each user
        
        Algorithm:
        1. For each expense, determine who paid and who owes
        2. Calculate the difference between what each person paid and their share
        3. Positive balance = person is owed money
        4. Negative balance = person owes money
        
        Args:
            expenses: Dictionary of expense_id -> Expense object
            
        Returns:
            Dictionary of user_id -> net_balance
        """
        user_balances = defaultdict(float)
        
        for expense_id, expense in expenses.items():
            # The person who paid has a positive balance initially
            user_balances[expense.paid_by] += expense.amount
            
            # Each participant reduces their balance by their share
            for user_id, share in expense.splits.items():
                user_balances[user_id] -= share
        
        return dict(user_balances)
    
    @staticmethod
    def get_transactions_needed(balances: Dict[int, float]) -> List[Tuple[int, int, float]]:
        """
        Convert net balances to list of transactions
        
        Algorithm:
        1. Separate users into debtors (negative balance) and creditors (positive balance)
        2. Match debtors with creditors
        3. Settle amounts owed
        
        Args:
            balances: Dictionary of user_id -> net_balance
            
        Returns:
            List of (from_user, to_user, amount) tuples representing settlements
        """
        transactions = []
        
        # Filter active users and round to prevent floating point issues
        balances = {uid: round(bal, 2) for uid, bal in balances.items()}
        
        # Separate debtors and creditors
        debtors = [(uid, -bal) for uid, bal in balances.items() if bal < -0.01]
        creditors = [(uid, bal) for uid, bal in balances.items() if bal > 0.01]
        
        debtors.sort(key=lambda x: x[1], reverse=True)
        creditors.sort(key=lambda x: x[1], reverse=True)
        
        # Match debtors with creditors
        i, j = 0, 0
        while i < len(debtors) and j < len(creditors):
            debtor_id, debt_amount = debtors[i]
            creditor_id, credit_amount = creditors[j]
            
            # Settle the minimum of debt and credit
            settlement_amount = min(debt_amount, credit_amount)
            settlement_amount = round(settlement_amount, 2)
            
            if settlement_amount > 0.01:
                transactions.append((debtor_id, creditor_id, settlement_amount))
            
            # Update amounts
            debtors[i] = (debtor_id, round(debt_amount - settlement_amount, 2))
            creditors[j] = (creditor_id, round(credit_amount - settlement_amount, 2))
            
            # Move to next if settled
            if abs(debtors[i][1]) < 0.01:
                i += 1
            if abs(creditors[j][1]) < 0.01:
                j += 1
        
        return transactions
    
    @staticmethod
    def get_who_owes_whom(balances: Dict[int, float], user_names: Dict[int, str] = None) -> Dict:
        """
        Get detailed information about who owes whom
        
        Args:
            balances: Dictionary of user_id -> net_balance
            user_names: Optional dictionary of user_id -> user_name
            
        Returns:
            Dictionary with debtors and creditors information
        """
        debtors = {}
        creditors = {}
        
        for uid, balance in balances.items():
            name = user_names.get(uid, f"User {uid}") if user_names else f"User {uid}"
            
            if balance < -0.01:
                debtors[uid] = {
                    'name': name,
                    'amount_owed': round(-balance, 2)
                }
            elif balance > 0.01:
                creditors[uid] = {
                    'name': name,
                    'amount_due': round(balance, 2)
                }
        
        return {
            'debtors': debtors,
            'creditors': creditors
        }
    
    @staticmethod
    def has_circular_debt(transactions: List[Tuple[int, int, float]]) -> bool:
        """
        Detect if there's circular debt pattern
        
        A -> B -> C -> A would be circular
        
        Args:
            transactions: List of (from_user, to_user, amount) tuples
            
        Returns:
            True if circular debt detected, False otherwise
        """
        if not transactions:
            return False
        
        # Build adjacency list
        graph = defaultdict(set)
        for from_user, to_user, _ in transactions:
            graph[from_user].add(to_user)
        
        # DFS to detect cycle
        def has_cycle_dfs(node, visited, rec_stack):
            visited.add(node)
            rec_stack.add(node)
            
            for neighbor in graph.get(node, set()):
                if neighbor not in visited:
                    if has_cycle_dfs(neighbor, visited, rec_stack):
                        return True
                elif neighbor in rec_stack:
                    return True
            
            rec_stack.remove(node)
            return False
        
        visited = set()
        for node in graph:
            if node not in visited:
                if has_cycle_dfs(node, visited, set()):
                    return True
        
        return False
