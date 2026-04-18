"""User Service for managing users"""
from typing import List, Optional, Dict
from src.models.user import User
from src.utils.validator import Validator


class UserService:
    """Service for managing users"""
    
    def __init__(self):
        """Initialize UserService"""
        self.users: Dict[int, User] = {}
        self.email_to_user: Dict[str, User] = {}
    
    def create_user(self, name: str, email: str, phone_numbers: Optional[List[str]] = None) -> Optional[User]:
        """
        Create a new user
        
        Args:
            name: User's full name
            email: User's email (must be unique)
            phone_numbers: List of phone numbers
            
        Returns:
            User object if successful, None otherwise
        """
        # Validate inputs
        if not Validator.validate_string(name, 1, 255):
            raise ValueError("Invalid name format")
        
        if not Validator.validate_email(email):
            raise ValueError("Invalid email format")
        
        # Check email uniqueness
        if email in self.email_to_user:
            raise ValueError(f"Email {email} already exists")
        
        # Validate phone numbers
        if phone_numbers:
            for phone in phone_numbers:
                if not Validator.validate_phone(phone):
                    raise ValueError(f"Invalid phone format: {phone}")
        
        # Create user
        user = User(name, email, phone_numbers or [])
        
        # Validate user
        if not user.validate_email():
            raise ValueError("User email validation failed")
        
        # Store user
        self.users[user.user_id] = user
        self.email_to_user[email] = user
        
        return user
    
    def get_user(self, user_id: int) -> Optional[User]:
        """Get user by ID"""
        return self.users.get(user_id)
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email"""
        return self.email_to_user.get(email)
    
    def get_all_users(self) -> List[User]:
        """Get all users"""
        return list(self.users.values())
    
    def add_phone_to_user(self, user_id: int, phone: str) -> bool:
        """Add phone number to user"""
        user = self.get_user(user_id)
        if user:
            return user.add_phone(phone)
        return False
    
    def remove_phone_from_user(self, user_id: int, phone: str) -> bool:
        """Remove phone number from user"""
        user = self.get_user(user_id)
        if user:
            return user.remove_phone(phone)
        return False
    
    def delete_user(self, user_id: int) -> bool:
        """Soft delete user"""
        user = self.get_user(user_id)
        if user:
            user.is_active = False
            return True
        return False
    
    def user_exists(self, user_id: int) -> bool:
        """Check if user exists"""
        return user_id in self.users and self.users[user_id].is_active
    
    def get_user_details(self, user_id: int) -> Optional[dict]:
        """Get user details"""
        user = self.get_user(user_id)
        return user.get_details() if user else None
