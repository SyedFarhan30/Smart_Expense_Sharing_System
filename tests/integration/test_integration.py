"""Integration Tests for Balance Calculation and Settlement"""
import pytest
from src.app import ExpenseSharingApp
from src.services.balance_calculator import BalanceCalculator
from src.services.settlement_engine import SettlementEngine


class TestBalanceCalculation:
    """Test cases for balance calculation - ALGORITHM 2"""
    
    @pytest.fixture
    def app(self):
        """Create a fresh app instance with test data"""
        app = ExpenseSharingApp()
        
        # Create users
        app.create_user("Ali", "ali@example.com")
        app.create_user("Sara", "sara@example.com")
        app.create_user("Ahmed", "ahmed@example.com")
        
        # Create group
        app.create_group("Friends", admin_id=1000)
        app.add_member_to_group(100, 1001)
        app.add_member_to_group(100, 1002)
        
        return app
    
    def test_simple_balance_calculation(self, app):
        """Test basic balance calculation"""
        # Ali pays 3000 for dinner, split equally among 3 people
        app.add_expense(
            group_id=100,
            paid_by=1000,
            amount=3000,
            description="Dinner",
            split_type="equal",
            participants=[1000, 1001, 1002]
        )
        
        balances = app.get_group_balances(100)
        
        # Ali paid 3000, owes 1000 -> balance = +2000
        assert balances.get(1000) == pytest.approx(2000)
        # Sara owes 1000 -> balance = -1000
        assert balances.get(1001) == pytest.approx(-1000)
        # Ahmed owes 1000 -> balance = -1000
        assert balances.get(1002) == pytest.approx(-1000)
    
    def test_multiple_expenses_balance(self, app):
        """Test balance calculation with multiple expenses - INTEGRATION TEST"""
        # Ali pays 3000 for dinner
        app.add_expense(
            group_id=100,
            paid_by=1000,
            amount=3000,
            description="Dinner",
            split_type="equal",
            participants=[1000, 1001, 1002]
        )
        
        # Sara pays 1500 for fuel
        app.add_expense(
            group_id=100,
            paid_by=1001,
            amount=1500,
            description="Fuel",
            split_type="equal",
            participants=[1000, 1001, 1002]
        )
        
        balances = app.get_group_balances(100)
        
        # Ali: paid 3000, owes 1000 + 500 = balance +1500
        assert balances.get(1000) == pytest.approx(1500)
        # Sara: paid 1500, owes 1000 + 500 = balance 0
        assert balances.get(1001) == pytest.approx(0, abs=0.1)
        # Ahmed: owes 1000 + 500 = balance -1500
        assert balances.get(1002) == pytest.approx(-1500)
    
    def test_who_owes_whom(self, app):
        """Test who owes whom calculation"""
        app.add_expense(
            group_id=100,
            paid_by=1000,
            amount=3000,
            description="Dinner",
            split_type="equal",
            participants=[1000, 1001, 1002]
        )
        
        who_owes = app.get_who_owes_whom(100)
        
        assert len(who_owes['debtors']) == 2  # Sara and Ahmed owe
        assert len(who_owes['creditors']) == 1  # Ali is owed
        assert who_owes['creditors'][1000]['amount_due'] == pytest.approx(2000)


class TestDebtSimplification:
    """Test cases for debt simplification - ALGORITHM 3"""
    
    def test_simplify_debts_basic(self):
        """Test basic debt simplification"""
        balances = {
            1000: 2000,   # Ali is owed 2000
            1001: -1000,  # Sara owes 1000
            1002: -1000   # Ahmed owes 1000
        }
        
        settlements = SettlementEngine.simplify_debts(balances)
        
        # Should result in 2 transactions minimum
        assert len(settlements) <= 2
        
        # Total amount should match
        total = sum(amt for _, _, amt in settlements)
        assert total == pytest.approx(2000)
    
    def test_circular_debt_detection(self):
        """Test detection of circular debts"""
        # A owes B, B owes C, C owes A
        transactions = [
            (1000, 1001, 100),
            (1001, 1002, 100),
            (1002, 1000, 100)
        ]
        
        assert BalanceCalculator.has_circular_debt(transactions)
    
    def test_no_circular_debt(self):
        """Test when there's no circular debt"""
        # A owes B, B owes C (linear chain)
        transactions = [
            (1000, 1001, 100),
            (1001, 1002, 100)
        ]
        
        assert not BalanceCalculator.has_circular_debt(transactions)
    
    def test_settlement_efficiency(self):
        """Test settlement efficiency calculation"""
        original_transactions = [
            (1000, 1001, 100),
            (1001, 1002, 100),
            (1002, 1003, 100),
            (1003, 1000, 100)
        ]
        
        simplified_transactions = [
            (1000, 1002, 100),
            (1001, 1003, 100)
        ]
        
        efficiency = SettlementEngine.calculate_settlement_efficiency(
            original_transactions,
            simplified_transactions
        )
        
        assert efficiency['original_transaction_count'] == 4
        assert efficiency['simplified_transaction_count'] == 2
        assert efficiency['reduction_percentage'] > 0
    
    def test_partial_settlement(self):
        """Test partial settlement between two users"""
        balances = {
            1000: 2000,
            1001: -1000,
            1002: -1000
        }
        
        # Sara settles 500 with Ali
        result = SettlementEngine.apply_partial_settlement(balances, 1001, 1000, 500)
        
        assert result is True
        assert balances[1000] == pytest.approx(1500)
        assert balances[1001] == pytest.approx(-500)


class TestEndToEndScenario:
    """End-to-end integration tests"""
    
    def test_splitwise_scenario(self):
        """Test the Splitwise example from assignment"""
        app = ExpenseSharingApp()
        
        # Create users
        ali = app.create_user("Ali", "ali@example.com")
        sara = app.create_user("Sara", "sara@example.com")
        ahmed = app.create_user("Ahmed", "ahmed@example.com")
        
        # Create group
        group = app.create_group("Trip", admin_id=ali.user_id)
        app.add_member_to_group(group.group_id, sara.user_id)
        app.add_member_to_group(group.group_id, ahmed.user_id)
        
        # Ali pays 3000 for dinner (split equally)
        app.add_expense(
            group_id=group.group_id,
            paid_by=ali.user_id,
            amount=3000,
            description="Dinner",
            split_type="equal",
            participants=[ali.user_id, sara.user_id, ahmed.user_id]
        )
        
        # Sara pays 1500 for fuel
        app.add_expense(
            group_id=group.group_id,
            paid_by=sara.user_id,
            amount=1500,
            description="Fuel",
            split_type="equal",
            participants=[ali.user_id, sara.user_id, ahmed.user_id]
        )
        
        # Get summary
        summary = app.get_group_summary(group.group_id)
        
        assert summary['total_expenses'] == 2
        assert summary['total_amount'] == 4500
        assert summary['member_count'] == 3
        
        # Get settlement plan
        settlement_plan = app.simplify_and_settle(group.group_id)
        
        # Should have settlement transactions
        assert settlement_plan['settlement_count'] > 0
        
        # Verify settlements satisfy balances
        balances = settlement_plan['balances']
        total_owed = sum(b for b in balances.values() if b > 0)
        total_owes = sum(-b for b in balances.values() if b < 0)
        
        # Total owed should equal total owes
        assert total_owed == pytest.approx(total_owes, rel=0.01)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
