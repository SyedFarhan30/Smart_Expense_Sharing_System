"""Unit Tests for Expense Management"""
import pytest
from src.models.expense import Expense
from src.services.expense_service import ExpenseService


class TestExpenseCreation:
    """Test cases for expense creation"""
    
    @pytest.fixture
    def expense_service(self):
        """Create a fresh ExpenseService instance"""
        return ExpenseService()
    
    def test_create_expense_equal_split(self, expense_service):
        """Test creating expense with equal split"""
        expense = expense_service.create_expense(
            group_id=100,
            paid_by=1001,
            amount=3000,
            description="Dinner",
            split_type="equal",
            participants=[1001, 1002, 1003]
        )
        assert expense is not None
        assert expense.amount == 3000
        assert len(expense.participants) == 3
    
    def test_equal_split_calculation(self, expense_service):
        """Test that equal split calculates correctly - ALGORITHM 1 TEST"""
        expense = expense_service.create_expense(
            group_id=100,
            paid_by=1001,
            amount=3000,
            description="Dinner",
            split_type="equal",
            participants=[1001, 1002, 1003]
        )
        # Each person should owe 1000
        for user_id in [1001, 1002, 1003]:
            assert expense.get_split_for_user(user_id) == pytest.approx(1000)
    
    def test_exact_split(self, expense_service):
        """Test creating expense with exact split"""
        splits = {1001: 1500, 1002: 1000, 1003: 500}
        expense = expense_service.create_expense(
            group_id=100,
            paid_by=1001,
            amount=3000,
            description="Dinner",
            split_type="exact"
        )
        assert expense_service.set_exact_split(expense.expense_id, splits)
    
    def test_exact_split_invalid_sum(self, expense_service):
        """Test that exact split with wrong sum is rejected - BOUNDARY TEST"""
        expense = expense_service.create_expense(
            group_id=100,
            paid_by=1001,
            amount=3000,
            description="Dinner"
        )
        splits = {1001: 1500, 1002: 1000}  # Sum is 2500, not 3000
        assert not expense_service.set_exact_split(expense.expense_id, splits)
    
    def test_percentage_split(self, expense_service):
        """Test creating expense with percentage split"""
        percentages = {1001: 50, 1002: 30, 1003: 20}
        expense = expense_service.create_expense(
            group_id=100,
            paid_by=1001,
            amount=1000,
            description="Dinner"
        )
        assert expense_service.set_percentage_split(expense.expense_id, percentages)
        
        # Verify splits
        assert expense.get_split_for_user(1001) == pytest.approx(500)
        assert expense.get_split_for_user(1002) == pytest.approx(300)
        assert expense.get_split_for_user(1003) == pytest.approx(200)
    
    def test_percentage_split_invalid_sum(self, expense_service):
        """Test that percentage split not summing to 100 is rejected - BOUNDARY TEST"""
        percentages = {1001: 50, 1002: 30}  # Sum is 80, not 100
        expense = expense_service.create_expense(
            group_id=100,
            paid_by=1001,
            amount=1000,
            description="Dinner"
        )
        assert not expense_service.set_percentage_split(expense.expense_id, percentages)
    
    def test_create_expense_invalid_amount(self, expense_service):
        """Test creating expense with invalid amount - BOUNDARY TEST"""
        with pytest.raises(ValueError):
            expense_service.create_expense(
                group_id=100,
                paid_by=1001,
                amount=-100,
                description="Dinner"
            )
    
    def test_create_expense_zero_amount(self, expense_service):
        """Test creating expense with zero amount - BOUNDARY TEST"""
        with pytest.raises(ValueError):
            expense_service.create_expense(
                group_id=100,
                paid_by=1001,
                amount=0,
                description="Dinner"
            )
    
    def test_equal_split_empty_participants(self, expense_service):
        """Test equal split with no participants - BOUNDARY TEST"""
        expense = expense_service.create_expense(
            group_id=100,
            paid_by=1001,
            amount=3000,
            description="Dinner"
        )
        assert not expense_service.set_equal_split(expense.expense_id, [])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
