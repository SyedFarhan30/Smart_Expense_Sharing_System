"""User Model"""
import re
from typing import List, Optional
from datetime import datetime


class User:
    """Represents a user in the expense sharing system"""
    
    _id_counter = 1000
    
    def __init__(self, name: str, email: str, phone_numbers: Optional[List[str]] = None):
        """
        Initialize a User
        
        Args:
            name: User's full name
            email: User's email (must be unique)
            phone_numbers: List of phone numbers
        """
        self.user_id = User._id_counter
        User._id_counter += 1
        self.name = name
        self.email = email
        self.phone_numbers = phone_numbers or []
        self.created_at = datetime.now()
        self.is_active = True
        
    def validate_email(self) -> bool:
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, self.email) is not None
    
    def validate_phone(self, phone: str) -> bool:
        """Validate phone number format (10 digits)"""
        pattern = r'^\d{10,15}$'
        return re.match(pattern, phone.replace('-', '').replace(' ', '')) is not None
    
    def add_phone(self, phone: str) -> bool:
        """Add a phone number to the user"""
        if self.validate_phone(phone):
            if phone not in self.phone_numbers:
                self.phone_numbers.append(phone)
                return True
        return False
    
    def remove_phone(self, phone: str) -> bool:
        """Remove a phone number from the user"""
        if phone in self.phone_numbers:
            self.phone_numbers.remove(phone)
            return True
        return False
    
    def get_details(self) -> dict:
        """Get user details as dictionary"""
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'phone_numbers': self.phone_numbers,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'is_active': self.is_active
        }
    
    def __str__(self) -> str:
        return f"User({self.user_id}, {self.name}, {self.email})"
    
    def __repr__(self) -> str:
        return f"User({self.name}, {self.email})"
    
    def __eq__(self, other) -> bool:
        if isinstance(other, User):
            return self.user_id == other.user_id
        return False
    
    def __hash__(self) -> int:
        return hash(self.user_id)
