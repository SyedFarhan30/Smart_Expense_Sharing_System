"""Unit Tests for User Management"""
import pytest
from src.models.user import User
from src.services.user_service import UserService
from src.utils.validator import Validator


class TestUserCreation:
    """Test cases for user creation and validation"""
    
    @pytest.fixture
    def user_service(self):
        """Create a fresh UserService instance"""
        return UserService()
    
    def test_create_user_success(self, user_service):
        """Test successful user creation"""
        user = user_service.create_user("Ali Khan", "ali@example.com", ["03001234567"])
        assert user is not None
        assert user.name == "Ali Khan"
        assert user.email == "ali@example.com"
        assert "03001234567" in user.phone_numbers
    
    def test_create_user_invalid_email_format(self, user_service):
        """Test user creation with invalid email - BOUNDARY TEST"""
        with pytest.raises(ValueError):
            user_service.create_user("Ali", "invalid.email", ["03001234567"])
    
    def test_create_user_duplicate_email(self, user_service):
        """Test that duplicate email is rejected - EQUIVALENCE PARTITION"""
        user_service.create_user("Ali", "ali@example.com")
        with pytest.raises(ValueError):
            user_service.create_user("Ahmed", "ali@example.com")
    
    def test_create_user_invalid_phone_format(self, user_service):
        """Test user creation with invalid phone - BOUNDARY TEST"""
        with pytest.raises(ValueError):
            user_service.create_user("Ali", "ali@example.com", ["123"])  # Too short
    
    def test_create_user_empty_name(self, user_service):
        """Test user creation with empty name - BOUNDARY TEST"""
        with pytest.raises(ValueError):
            user_service.create_user("", "ali@example.com")
    
    def test_add_multiple_phones_to_user(self, user_service):
        """Test adding multiple phone numbers to a user"""
        user = user_service.create_user("Ali", "ali@example.com", ["03001234567"])
        assert user_service.add_phone_to_user(user.user_id, "03009876543")
        user = user_service.get_user(user.user_id)
        assert len(user.phone_numbers) == 2
    
    def test_user_uniqueness(self, user_service):
        """Test that each user has unique ID"""
        user1 = user_service.create_user("Ali", "ali@example.com")
        user2 = user_service.create_user("Sara", "sara@example.com")
        assert user1.user_id != user2.user_id


class TestValidator:
    """Test cases for input validation"""
    
    def test_validate_email_valid(self):
        """Test validation of valid email"""
        assert Validator.validate_email("test@example.com")
    
    def test_validate_email_invalid(self):
        """Test validation of invalid email"""
        assert not Validator.validate_email("invalid.email")
        assert not Validator.validate_email("test@")
    
    def test_validate_phone_valid(self):
        """Test validation of valid phone"""
        assert Validator.validate_phone("03001234567")
    
    def test_validate_phone_invalid(self):
        """Test validation of invalid phone - BOUNDARY TEST"""
        assert not Validator.validate_phone("123")  # Too short
    
    def test_validate_amount_positive(self):
        """Test validation of positive amount"""
        assert Validator.validate_amount(100.50)
    
    def test_validate_amount_negative(self):
        """Test validation of negative amount - BOUNDARY TEST"""
        assert not Validator.validate_amount(-100)
    
    def test_validate_amount_zero(self):
        """Test validation of zero amount - BOUNDARY TEST"""
        assert not Validator.validate_amount(0)
    
    def test_validate_percentage_valid(self):
        """Test validation of valid percentage"""
        assert Validator.validate_percentage(50)
    
    def test_validate_percentage_boundary(self):
        """Test validation of boundary percentages"""
        assert Validator.validate_percentage(0)
        assert Validator.validate_percentage(100)
        assert not Validator.validate_percentage(150)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
